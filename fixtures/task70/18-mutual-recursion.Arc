// SPDX-License-Identifier: Apache-2.0

private int even(int value) {
    if (value == 0) {
        return 1;
    } else {
        return odd(value - 1);
    };
};

private int odd(int value) {
    if (value == 0) {
        return 0;
    } else {
        return even(value - 1);
    };
};

public int main() {
    return even(4) + odd(3);
};
