import os
import numpy as np
from data_loader.data_loader import load_CIFAR10
import matplotlib.pyplot as plt

def load_data():
    FOLDERNAME=os.getcwd()
    WORK_DIR = FOLDERNAME
    print(f"FOLDERNAME: ", FOLDERNAME)
    print(f"WORK_DIR: ", WORK_DIR)

    cifar10_dir = "./data/cifar-10-batches-py"

    # Cleaning up variables to prevent loading data multiple times (which may cause memory issue)
    try:
        del X_train, y_train
        del X_test, y_test
        print('Clear previously loaded data.')
    except:
        pass

    X_train, y_train, X_test, y_test = load_CIFAR10(cifar10_dir)


def __main__():
    if __name__ == "__main__":
        load_data()
