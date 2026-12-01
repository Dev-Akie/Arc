// SPDX-License-Identifier: Apache-2.0

private int scoped(int value) {
    {
        var inner = value + 1;
        if (inner == 26) {
            print(inner);
        };
    };
    return value;
};

public int main() {
    return scoped(25);
};
