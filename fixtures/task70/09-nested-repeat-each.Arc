// SPDX-License-Identifier: Apache-2.0

public int main() {
    int[] outer_values = [1, 2];
    int[] inner_values = [3, 4];
    var total = 0;
    repeat each outer in outer_values {
        repeat each inner in inner_values {
            total += outer + inner;
        };
    };
    return total;
};
