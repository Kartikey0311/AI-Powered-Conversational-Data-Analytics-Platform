
from pathlib import Path
from uuid import uuid4
from io import BytesIO

import pandas as pd
from fastapi import UploadFile

UPLOADED_DIR = Path("data/uploads")
UPLOADED_DIR.mkdir(parents = True , exist_ok= True)

MAX_FILE_SIZE = 10 * 1024 * 1024
#10 mb

async def upload_dataset(file : UploadFile):
    if not file.filename or not file.filename.lower().endswith("csv"):
        raise ValueError("only csv files are supported")

    content = await file.read(MAX_FILE_SIZE + 1)

    if len(content) > MAX_FILE_SIZE : 
        raise ValueError("file exceeds max size")

    try:
        df = pd.read_csv(BytesIO(content))
    except(pd.errors.ParserError , pd.errors.EmptyDataError , UnicodeDecodeError) as exc:
        raise ValueError("Unable to read csv , pls check the file ") from exc

    if df.empty:
        raise ValueError("csv file is empty")

    if len(df.columns) == 0:
        raise ValueError("Csv contains 0 columns")

    dataset_id = str(uuid4())

    file_path = UPLOADED_DIR / f"{dataset_id}.csv"
    file_path.write_bytes(content)

    return {
    "message": "Dataset uploaded successfully",
    "dataset_id": dataset_id,
    "filename": file.filename,
    "rows": len(df),
    "columns_count": len(df.columns),
    "columns": df.columns.tolist()
}