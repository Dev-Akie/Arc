// SPDX-License-Identifier: Apache-2.0

public int main() {
    int[] values = [1, 2, 3];
    var total = 0;
    repeat each (index, value) in values {
        total += index + value;
    };
    return total + 53;
};

