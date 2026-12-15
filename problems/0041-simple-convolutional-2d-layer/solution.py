import numpy as np

def simple_conv2d(input_matrix: np.ndarray, kernel: np.ndarray, padding: int, stride: int):
    input_height, input_width = input_matrix.shape
    kernel_height, kernel_width = kernel.shape

    # Add zero padding around the input
    padded_input = np.pad(
        input_matrix,
        ((padding, padding), (padding, padding)),
        mode="constant"
    )

    # Calculate output dimensions
    output_height = ((input_height + 2 * padding - kernel_height) // stride) + 1
    output_width = ((input_width + 2 * padding - kernel_width) // stride) + 1

    # Create output matrix
    output_matrix = np.zeros((output_height, output_width))

    # Perform convolution
    for i in range(output_height):
        for j in range(output_width):

            # Top-left corner of the current window
            start_row = i * stride
            start_col = j * stride

            # Extract the window
            window = padded_input[
                start_row:start_row + kernel_height,
                start_col:start_col + kernel_width
            ]

            # Element-wise multiplication and sum
            output_matrix[i, j] = np.sum(window * kernel)

    return output_matrix