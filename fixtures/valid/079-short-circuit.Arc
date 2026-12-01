// SPDX-License-Identifier: Apache-2.0

public int main() {
    bool left = false && (1 / 0 == 0);
    bool right = true || (1 / 0 == 0);
    if (!left && right) {
        return 79;
    };
    return 0;
};

