// SPDX-License-Identifier: Apache-2.0

public int main() {
    var total = 0;
    repeat outer from 1 to 3 {
        repeat inner from 1 to 3 {
            if (inner == 2) {
                continue;
            };
            total += 1;
            if (total == 4) {
                break;
            };
        };
    };
    return total;
};
