// SPDX-License-Identifier: Apache-2.0

private int sum_to(int value) {
    if (value == 0) {
        return 0;
    } else {
        var prior = sum_to(value - 1);
        {
            var contribution = value;
            return prior + contribution;
        };
    };
};

public int main() {
    return sum_to(4);
};
