// SPDX-License-Identifier: Apache-2.0

public int main() {
    var outer = 0;
    var total = 0;
    while (outer < 2) {
        var inner = 0;
        while (inner < 2) {
            total += 1;
            inner += 1;
        };
        outer += 1;
    };
    return total;
};
