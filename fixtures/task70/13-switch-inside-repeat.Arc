// SPDX-License-Identifier: Apache-2.0

public int main() {
    var total = 0;
    repeat index from 1 to 3 {
        switch (index) {
            option 1 {
                total += 1;
            }
            option 2 {
                total += 2;
            }
            default {
                total += 3;
            }
        };
    };
    return total;
};
