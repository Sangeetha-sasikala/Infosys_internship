from ultralytics import YOLO
import supervision as sv

model = YOLO("yolov8n.pt")

tracker = sv.ByteTrack()

box_annotator = sv.BoxAnnotator()
label_annotator = sv.LabelAnnotator()

unique_ids = set()

def process_frame(frame):

    global unique_ids

    results = model(frame)[0]

    detections = sv.Detections.from_ultralytics(results)

    detections = tracker.update_with_detections(detections)

    labels = []

    for tracker_id in detections.tracker_id:

        if tracker_id is not None:
            unique_ids.add(tracker_id)

        labels.append(f"ID {tracker_id}")

    frame = box_annotator.annotate(frame, detections)
    frame = label_annotator.annotate(frame, detections, labels)

    people_count = len(unique_ids)

    return frame, people_count