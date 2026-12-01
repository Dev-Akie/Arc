// SPDX-License-Identifier: Apache-2.0

private int countdown(int value) {
    if (value == 0) {
        return 0;
    } else {
        return 1 + countdown(value - 1);
    };
};

public int main() {
    return countdown(3) + 83;
};

