// SPDX-License-Identifier: Apache-2.0

public int main() {
    var index = 0;
    var total = 0;
    while (index < 3) {
        switch (index) {
            option 0 {
                total += 10;
            }
            option 1 {
                total += 20;
            }
            default {
                total += 30;
            }
        };
        index += 1;
    };
    return total;
};
