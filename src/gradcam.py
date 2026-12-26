import numpy as np
import tensorflow as tf
import cv2


def make_gradcam_heatmap(image_batch, model):
    """Create Grad-CAM using MobileNetV2's final convolutional feature map."""
    backbone = model.get_layer("mobilenetv2_1.00_224")
    grad_model = tf.keras.models.Model(
        inputs=model.inputs,
        outputs=[backbone.get_layer("out_relu").output, model.output],
    )
    with tf.GradientTape() as tape:
        conv_outputs, predictions = grad_model(image_batch, training=False)
        class_index = tf.argmax(predictions[0])
        class_score = predictions[:, class_index]
    grads = tape.gradient(class_score, conv_outputs)
    pooled_grads = tf.reduce_mean(grads, axis=(0, 1, 2))
    conv_outputs = conv_outputs[0]
    heatmap = tf.reduce_sum(conv_outputs * pooled_grads, axis=-1)
    heatmap = tf.maximum(heatmap, 0)
    maximum = tf.reduce_max(heatmap)
    heatmap = heatmap / (maximum + tf.keras.backend.epsilon())
    return heatmap.numpy()


def overlay_heatmap(rgb_image, heatmap, alpha=0.4):
    heatmap = cv2.resize(heatmap, (rgb_image.shape[1], rgb_image.shape[0]))
    heatmap = np.uint8(255 * heatmap)
    colored = cv2.applyColorMap(heatmap, cv2.COLORMAP_JET)
    colored = cv2.cvtColor(colored, cv2.COLOR_BGR2RGB)
    return np.uint8(np.clip((1 - alpha) * rgb_image + alpha * colored, 0, 255))
