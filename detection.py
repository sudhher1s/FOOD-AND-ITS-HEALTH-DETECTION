import os
import sys
import logging
from dataclasses import dataclass, field
from typing import List
from PIL import Image
import numpy as np

# Add Mask_RCNN to path
sys.path.insert(0, os.path.join(os.path.dirname(__file__), 'Mask_RCNN-master'))

try:
    import telegram_bot.config as config
except ImportError:
    try:
        import config  # type: ignore
    except ImportError:
        class _Cfg:
            MODEL_WEIGHTS_PATH = "models/mask_rcnn_coco.h5"
            DETECTION_MIN_CONFIDENCE = 0.7
        config = _Cfg()

logger = logging.getLogger("foodkcal-detect")

# COCO classes that are food-related with calorie estimates
COCO_FOOD_CLASSES = {
    47: ("apple", 52),
    48: ("sandwich", 250),
    49: ("orange", 62),
    50: ("broccoli", 55),
    51: ("carrot", 41),
    52: ("hot dog", 290),
    53: ("pizza slice", 285),
    54: ("donut", 195),
    55: ("cake", 257),
    46: ("banana", 105),
}

@dataclass
class FoodDetectionResult:
    classes: List[str]
    calories: float
    notes: str
    confidence: List[float] = field(default_factory=list)

class MaskRCNNDetector:
    def __init__(self, weights_path: str | None = None):
        self.weights_path = weights_path or getattr(config, 'MODEL_WEIGHTS_PATH', 'models/mask_rcnn_coco.h5')
        self.model = None
        self.available = False
        self._load()

    def _load(self):
        if not os.path.exists(self.weights_path):
            logger.warning("Weights missing: %s", self.weights_path)
            return
            
        try:
            from mrcnn import model as modellib
            from mrcnn import config as mrcnn_config
            
            class InferenceConfig(mrcnn_config.Config):
                NAME = "coco_inference"
                GPU_COUNT = 1
                IMAGES_PER_GPU = 1
                NUM_CLASSES = 1 + 80  # COCO has 80 classes
                DETECTION_MIN_CONFIDENCE = getattr(config, 'DETECTION_MIN_CONFIDENCE', 0.7)
                
            inference_config = InferenceConfig()
            self.model = modellib.MaskRCNN(mode="inference", model_dir="./logs", config=inference_config)
            self.model.load_weights(self.weights_path, by_name=True)
            self.available = True
            logger.info("✓ Mask R-CNN model loaded: %s", self.weights_path)
        except Exception as e:
            logger.error("Model load failed: %s", e, exc_info=True)

    def detect(self, image: Image.Image) -> FoodDetectionResult:
        if not self.available:
            return FoodDetectionResult([], 0.0, f"Model not loaded. Check: {self.weights_path}", [])
            
        arr = np.array(image.convert("RGB"))
        results = self.model.detect([arr], verbose=0)
        r = results[0]
        
        class_ids = r.get('class_ids', [])
        scores = r.get('scores', [])
        
        # Filter to food items only
        food_items = []
        confidences = []
        total_calories = 0.0
        
        for class_id, score in zip(class_ids, scores):
            if class_id in COCO_FOOD_CLASSES:
                food_name, cal_per_item = COCO_FOOD_CLASSES[class_id]
                food_items.append(food_name)
                confidences.append(float(score))
                total_calories += cal_per_item
        
        if not food_items:
            return FoodDetectionResult(
                [],
                0.0,
                "No food items detected. Try uploading an image with recognizable food (fruits, pizza, sandwich, etc.).",
                []
            )
        
        notes = f"✓ Real Mask R-CNN detection complete. Detected {len(food_items)} food item(s)."
        return FoodDetectionResult(food_items, total_calories, notes, confidences)

def get_detector() -> MaskRCNNDetector:
    global _detector_instance
    if _detector_instance is None:
        _detector_instance = MaskRCNNDetector()
    return _detector_instance

_detector_instance = None
