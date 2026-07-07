def estimate_gaze(faces, frame_width):
    if len(faces) == 0:
        return "No Face"

    (x, y, w, h) = faces[0]
    center_x = x + w // 2

    if center_x < frame_width * 0.3:
        return "Looking Left"
    elif center_x > frame_width * 0.7:
        return "Looking Right"
    else:
        return "Center"