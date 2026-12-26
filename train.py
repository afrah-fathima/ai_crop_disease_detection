import argparse
import json
from pathlib import Path

import tensorflow as tf
from tensorflow.keras import layers, Model

IMG_SIZE = (224, 224)
BATCH_SIZE = 32
SEED = 42


def build_model(num_classes: int):
    inputs = layers.Input(shape=(224, 224, 3), name="image")
    x = layers.Lambda(
        tf.keras.applications.mobilenet_v2.preprocess_input,
        name="mobilenet_preprocessing",
    )(inputs)
    backbone = tf.keras.applications.MobileNetV2(
        input_shape=(224, 224, 3),
        include_top=False,
        weights="imagenet",
    )
    backbone.trainable = False
    x = backbone(x, training=False)
    x = layers.GlobalAveragePooling2D()(x)
    x = layers.Dropout(0.25)(x)
    outputs = layers.Dense(num_classes, activation="softmax", name="predictions")(x)
    return Model(inputs, outputs), backbone


def main():
    parser = argparse.ArgumentParser(description="Train a PlantVillage MobileNetV2 classifier.")
    parser.add_argument("--data_dir", required=True, help="Folder with one subfolder per class.")
    parser.add_argument("--epochs", type=int, default=8)
    parser.add_argument("--fine_tune_epochs", type=int, default=0)
    parser.add_argument("--output_dir", default="models")
    args = parser.parse_args()

    data_dir = Path(args.data_dir)
    output_dir = Path(args.output_dir)
    output_dir.mkdir(parents=True, exist_ok=True)

    train_ds = tf.keras.utils.image_dataset_from_directory(
        data_dir, validation_split=0.2, subset="training", seed=SEED,
        image_size=IMG_SIZE, batch_size=BATCH_SIZE,
    )
    val_ds = tf.keras.utils.image_dataset_from_directory(
        data_dir, validation_split=0.2, subset="validation", seed=SEED,
        image_size=IMG_SIZE, batch_size=BATCH_SIZE,
    )
    class_names = train_ds.class_names
    (output_dir / "class_names.json").write_text(
        json.dumps(class_names, indent=2), encoding="utf-8"
    )

    autotune = tf.data.AUTOTUNE
    train_ds = train_ds.shuffle(1000).prefetch(autotune)
    val_ds = val_ds.prefetch(autotune)

    model, backbone = build_model(len(class_names))
    model.compile(
        optimizer=tf.keras.optimizers.Adam(1e-3),
        loss="sparse_categorical_crossentropy",
        metrics=["accuracy"],
    )
    callbacks = [
        tf.keras.callbacks.EarlyStopping(patience=3, restore_best_weights=True),
        tf.keras.callbacks.ModelCheckpoint(
            str(output_dir / "best_model.keras"), save_best_only=True,
            monitor="val_accuracy", mode="max",
        ),
    ]
    model.fit(train_ds, validation_data=val_ds, epochs=args.epochs, callbacks=callbacks)

    if args.fine_tune_epochs > 0:
        backbone.trainable = True
        # Fine-tune only the later layers; keep BatchNorm layers frozen.
        for layer in backbone.layers[:-30]:
            layer.trainable = False
        for layer in backbone.layers:
            if isinstance(layer, layers.BatchNormalization):
                layer.trainable = False
        model.compile(
            optimizer=tf.keras.optimizers.Adam(1e-5),
            loss="sparse_categorical_crossentropy",
            metrics=["accuracy"],
        )
        model.fit(
            train_ds, validation_data=val_ds, epochs=args.fine_tune_epochs,
            callbacks=callbacks,
        )

    final_path = output_dir / "crop_disease_model.keras"
    model.save(final_path)
    print(f"\nSaved model: {final_path}")
    print(f"Saved class names: {output_dir / 'class_names.json'}")
    print("Next: streamlit run app.py")


if __name__ == "__main__":
    main()
