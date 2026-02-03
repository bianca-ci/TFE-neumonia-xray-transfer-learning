
import os
import numpy as np
from tensorflow.keras.preprocessing.image import ImageDataGenerator
from sklearn.utils.class_weight import compute_class_weight

def get_data_generators(
    dataset_path,
    img_size,
    batch_size,
    augment=True
):
    """
    Crea generadores train/val/test y calcula class_weight
    """

    if augment:
        train_datagen = ImageDataGenerator(
            rescale=1./255,
            rotation_range=10,
            width_shift_range=0.05,
            height_shift_range=0.05,
            zoom_range=0.10,
            brightness_range=[0.7, 1.3],
            horizontal_flip=True
        )
    else:
        train_datagen = ImageDataGenerator(rescale=1./255)

    val_datagen = ImageDataGenerator(rescale=1./255)
    test_datagen = ImageDataGenerator(rescale=1./255)

    train_gen = train_datagen.flow_from_directory(
        os.path.join(dataset_path, "train"),
        target_size=(img_size, img_size),
        batch_size=batch_size,
        class_mode="binary",
        shuffle=True
    )

    val_gen = val_datagen.flow_from_directory(
        os.path.join(dataset_path, "val"),
        target_size=(img_size, img_size),
        batch_size=batch_size,
        class_mode="binary",
        shuffle=False
    )

    test_gen = test_datagen.flow_from_directory(
        os.path.join(dataset_path, "test"),
        target_size=(img_size, img_size),
        batch_size=batch_size,
        class_mode="binary",
        shuffle=False
    )

    y_train = train_gen.classes
    weights = compute_class_weight(
        class_weight="balanced",
        classes=np.unique(y_train),
        y=y_train
    )

    class_weight = {0: weights[0], 1: weights[1]}

    return train_gen, val_gen, test_gen, class_weight
