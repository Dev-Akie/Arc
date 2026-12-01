// SPDX-License-Identifier: Apache-2.0

private int fibonacci(int value) {
    if (value <= 1) {
        return value;
    } else {
        return fibonacci(value - 1) + fibonacci(value - 2);
    };
};

public int main() {
    return fibonacci(5);
};
