// SPDX-License-Identifier: Apache-2.0

public int main() {
    var outer = 0;
    var total = 0;
    do {
        var inner = 0;
        do {
            total += 1;
            inner += 1;
        } while (inner < 2);
        outer += 1;
    } while (outer < 2);
    return total;
};
