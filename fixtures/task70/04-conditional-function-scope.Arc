// SPDX-License-Identifier: Apache-2.0

private int choose(int value) {
    if (value > 1) {
        return 41;
    } else {
        if (value == 1) {
            return 42;
        } else {
            return 43;
        };
    };
};

public int main() {
    return choose(2);
};
