// SPDX-License-Identifier: Apache-2.0

public int main() {
    var total = 0;
    repeat outer from 1 to 2 {
        repeat inner from 1 to 2 {
            total += 1;
        };
    };
    return total + 66;
};

