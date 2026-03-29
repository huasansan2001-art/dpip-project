import os
import urllib.request
import sys
import zipfile
import logging

logger = logging.getLogger(__name__)

class FMADataset:
    URL_metadata: str = "https://os.unil.cloud.switch.ch/fma/fma_metadata.zip"
    URL_dataset_small: str = "https://os.unil.cloud.switch.ch/fma/fma_small.zip"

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
        return basename

    @staticmethod
    def unzip(path:str) -> None:
        with zipfile.ZipFile(path, "r") as zip_file:
            zip_file.extractall(path)

    def __init__(self):
        logger.info(f"Downloading FMA datasets")
        metadata_path = FMADataset._download(self.URL_metadata, "data")
        dataset_path = FMADataset._download(self.URL_dataset_small, "data")
        logger.info(f"Unpacking FMA datasets")
        FMADataset.unzip(metadata_path)
        FMADataset.unzip(dataset_path)
        logger.info(f"Finished unpacking FMA datasets")

