// SPDX-License-Identifier: Apache-2.0

private int countdown(int value) {
    if (value == 0) {
        return 0;
    };
    var next = value - 1;
    return 1 + countdown(next);
};

public int main() {
    return countdown(5);
};
