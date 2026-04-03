import mediapipe as mp

class HandTracker:

    def __init__(self, model_path):
        BaseOptions = mp.tasks.BaseOptions
        HandLandmarker = mp.tasks.vision.HandLandmarker
        HandLandmarkerOptions = mp.tasks.vision.HandLandmarkerOptions
        VisionRunningMode = mp.tasks.vision.RunningMode

        options = HandLandmarkerOptions(
            base_options=BaseOptions(model_asset_path=model_path),
            running_mode=VisionRunningMode.VIDEO,
            num_hands=1
        )

        self.landmarker = HandLandmarker.create_from_options(options)
        self.timestamp = 0

    def process(self, frame):
        mp_image = mp.Image(
            image_format=mp.ImageFormat.SRGB,
            data=frame
        )

        results = self.landmarker.detect_for_video(mp_image, self.timestamp)
        self.timestamp += 1

        return results