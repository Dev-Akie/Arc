// SPDX-License-Identifier: Apache-2.0

private int factorial(int value) {
    if (value <= 1) {
        return 1;
    } else {
        return value * factorial(value - 1);
    };
};

public int main() {
    return factorial(4);
};
