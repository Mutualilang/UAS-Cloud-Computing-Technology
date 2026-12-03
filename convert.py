import asyncio
from ultralytics.data.converter import convert_ndjson_to_yolo

asyncio.run(convert_ndjson_to_yolo("ModelTraining/m0_v2.ndjson"))