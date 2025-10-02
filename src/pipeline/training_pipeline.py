
"""

In this file we are creating full pipeline means [if we run this file then all the end-to-end ml project will run one-by-one like {data_ingestion, data_tranformation, model_traing}]

"""


import os, sys
from src.logger import logging
from src.exception import CustomException
from src.components.data_ingestion import DataIngestion
from src.components.data_transformation import DataTransformation
from src.components.model_training import ModelTrainer
from dataclasses import dataclass

if __name__ == "__main__":

    logging.info("Data Ingestion Started")

    obj = DataIngestion()
    train_data_path, test_data_path = obj.initiate_data_ingestion()

    logging.info("Data DataTransformation Started")
    
    data_transformation = DataTransformation()
    train_arr, test_arr, _ = data_transformation.initiate_data_transformation(train_data_path, test_data_path)

    logging.info("Machine Learning Model Training Started")
    model_training = ModelTrainer()
    model_training.initiate_model_trainer(train_arr, test_arr)

    # NOTE: if we had more things like [model-evaluation,.....] yet, we difine things here like an above