import os
import urllib.request
import sys
import zipfile
import logging
from pathlib import Path

from tqdm import tqdm

logging.basicConfig(level=logging.INFO)

logger = logging.getLogger(__name__)

class FMADataset:
    URL_metadata: str = "https://os.unil.cloud.switch.ch/fma/fma_metadata.zip"
    URL_dataset_small: str = "https://os.unil.cloud.switch.ch/fma/fma_small.zip"
    data_dir: str = "./data/"

    @staticmethod
    def _download(url: str, folder:str) -> str:
        if not os.path.isdir(folder):
            os.mkdir(folder)
        basename = os.path.basename(url)
        path = os.path.join(folder, basename)

        if not os.path.exists(path):
            logger.info(f"Downloading {basename}...")
            urllib.request.urlretrieve(url, filename=f"{path}.tmp")
            os.rename(f"{path}.tmp", path)
        return path

    @staticmethod
    def unzip(path:str) -> None:
        target_dir = FMADataset.data_dir + Path(path).stem
        if not os.path.exists(target_dir):
            with zipfile.ZipFile(path, "r") as zip_file:
                for file in tqdm(iterable=zip_file.namelist(), total=len(zip_file.namelist()), unit="file", desc="Extracting"):
                    zip_file.extract(member=file, path=FMADataset.data_dir)

    def __init__(self):
        logger.info(f"Downloading FMA datasets")
        metadata_path = FMADataset._download(self.URL_metadata, self.data_dir)
        dataset_path = FMADataset._download(self.URL_dataset_small, self.data_dir)
        logger.info(f"Unpacking FMA datasets")
        FMADataset.unzip(metadata_path)
        FMADataset.unzip(dataset_path)
        logger.info(f"Finished unpacking FMA datasets")

