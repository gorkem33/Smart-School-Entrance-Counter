import argparse
from pathlib import Path

import cv2
from ultralytics import YOLO


def parse_args():
    parser = argparse.ArgumentParser(
        description="Smart School Entrance Counter"
    )

    parser.add_argument(
        "--source",
        type=str,
        default="test.mp4",
        help="Input video file path"
    )

    parser.add_argument(
        "--output",
        type=str,
        default="output.mp4",
        help="Output video file path"
    )

    parser.add_argument(
        "--model",
        type=str,
        default="yolo11n.pt",
        help="YOLO model"
    )

    parser.add_argument(
        "--confidence",
        type=float,
        default=0.35,
        help="Minimum detection confidence"
    )

    parser.add_argument(
        "--line-position",
        type=float,
        default=0.5,
        help="Horizontal line position (0.0 to 1.0)"
    )

    return parser.parse_args()


def main():

    args = parse_args()

    print("=" * 45)
    print("SMART SCHOOL ENTRANCE COUNTER")
    print("=" * 45)

    if not 0.0 < args.line_position < 1.0:
        print("ERROR: Line position must be between 0 and 1.")
        return

    # Check input video
    video_path = Path(args.source)

    if not video_path.exists():
        print(f"ERROR: Video not found: {video_path}")
        print("Please upload a video file to the project folder.")
        return

    # Load YOLO model
    print("[INFO] Loading YOLO model...")
    model = YOLO(args.model)

    # Open video
    cap = cv2.VideoCapture(str(video_path))

    if not cap.isOpened():
        print("[ERROR] Could not open video.")
        return

    width = int(cap.get(cv2.CAP_PROP_FRAME_WIDTH))
    height = int(cap.get(cv2.CAP_PROP_FRAME_HEIGHT))
    fps = cap.get(cv2.CAP_PROP_FPS)

    if fps <= 0:
        fps = 25.0

    print(f"[INFO] Video resolution: {width}x{height}")
    print(f"[INFO] FPS: {fps}")

    # Virtual counting line
    line_y = int(height * args.line_position)

    # Create output video
    output_path = Path(args.output)
    output_path.parent.mkdir(parents=True, exist_ok=True)

    fourcc = cv2.VideoWriter_fourcc(*"mp4v")

    out = cv2.VideoWriter(
        str(output_path),
        fourcc,
        fps,
        (width, height)
    )

    if not out.isOpened():
        print("[ERROR] Could not create output video.")
        cap.release()
        return

    # Counters
    entered = 0
    exited = 0

    # Track previous positions
    previous_positions = {}

    # Track counted IDs to prevent repeated counting
    counted_in = set()
    counted_out = set()

    frame_count = 0

    print("[INFO] Processing video...")

    while True:

        success, frame = cap.read()

        if not success:
            break

        frame_count += 1

        # Detect and track people
        results = model.track(
            frame,
            persist=True,
            tracker="bytetrack.yaml",
            classes=[0],
            conf=args.confidence,
            verbose=False
        )

        # Draw virtual line
        cv2.line(
            frame,
            (0, line_y),
            (width, line_y),
            (0, 255, 255),
            3
        )

        cv2.putText(
            frame,
            "COUNTING LINE",
            (20, max(25, line_y - 15)),
            cv2.FONT_HERSHEY_SIMPLEX,
            0.7,
            (0, 255, 255),
            2
        )

        # Process tracked people
        if (
            results
            and results[0].boxes is not None
            and results[0].boxes.id is not None
        ):

            boxes = results[0].boxes

            track_ids = boxes.id.int().cpu().tolist()
            coordinates = boxes.xyxy.cpu().numpy()

            for track_id, box in zip(track_ids, coordinates):

                x1, y1, x2, y2 = map(int, box)

                # Bottom-center of bounding box
                center_x = (x1 + x2) // 2
                center_y = y2

                # Draw bounding box
                cv2.rectangle(
                    frame,
                    (x1, y1),
                    (x2, y2),
                    (0, 255, 0),
                    2
                )

                # Draw tracking point
                cv2.circle(
                    frame,
                    (center_x, center_y),
                    5,
                    (0, 0, 255),
                    -1
                )

                # Display ID
                cv2.putText(
                    frame,
                    f"ID: {track_id}",
                    (x1, max(20, y1 - 10)),
                    cv2.FONT_HERSHEY_SIMPLEX,
                    0.6,
                    (0, 255, 0),
                    2
                )

                # Check line crossing
                if track_id in previous_positions:

                    previous_y = previous_positions[track_id]

                    # Top to bottom = IN
                    if previous_y < line_y <= center_y:

                        if track_id not in counted_in:
                            entered += 1
                            counted_in.add(track_id)

                            print(
                                f"[IN] Person {track_id} | Total IN: {entered}"
                            )

                    # Bottom to top = OUT
                    elif previous_y > line_y >= center_y:

                        if track_id not in counted_out:
                            exited += 1
                            counted_out.add(track_id)

                            print(
                                f"[OUT] Person {track_id} | Total OUT: {exited}"
                            )

                previous_positions[track_id] = center_y

        # Statistics panel
        cv2.rectangle(
            frame,
            (10, 10),
            (330, 145),
            (25, 25, 25),
            -1
        )

        cv2.putText(
            frame,
            "SCHOOL ENTRANCE COUNTER",
            (20, 38),
            cv2.FONT_HERSHEY_SIMPLEX,
            0.6,
            (255, 255, 255),
            2
        )

        cv2.putText(
            frame,
            f"IN: {entered}",
            (20, 78),
            cv2.FONT_HERSHEY_SIMPLEX,
            0.9,
            (0, 255, 0),
            2
        )

        cv2.putText(
            frame,
            f"OUT: {exited}",
            (170, 78),
            cv2.FONT_HERSHEY_SIMPLEX,
            0.9,
            (0, 0, 255),
            2
        )

        cv2.putText(
            frame,
            f"NET: {entered - exited}",
            (20, 120),
            cv2.FONT_HERSHEY_SIMPLEX,
            0.8,
            (255, 255, 255),
            2
        )

        # Save processed frame
        out.write(frame)

        if frame_count % 30 == 0:
            print(f"[INFO] Processed {frame_count} frames")

    # Release resources
    cap.release()
    out.release()

    print("\n" + "=" * 45)
    print("FINAL COUNTING RESULTS")
    print("=" * 45)

    print(f"Total frames processed: {frame_count}")
    print(f"People entered: {entered}")
    print(f"People exited: {exited}")
    print(f"Net count: {entered - exited}")
    print(f"Output video: {output_path}")

    print("=" * 45)
    print("[SUCCESS] Processing completed!")


if __name__ == "__main__":
    main()