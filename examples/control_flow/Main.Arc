// SPDX-License-Identifier: Apache-2.0

public int main() {
    int total = 0;
    repeat i from 1 to 3 {
        total += i;
    };
    int[] values = [2, 4, 6];
    repeat each (index, value) in values {
        print("{index}: {value}");
    };
    if (((total == 6) && (values.length == 3))) {
        print("total {total}");
    }
    else {
        print("unexpected");
    };
    switch (total) {
        option 0 {
            print("zero");
        }
        option 6 {
            print("six");
        }
        default {
            print("other");
        }
    };
    int count = 0;
    while ((count < 2)) {
        count += 1;
    };
    do {
        count -= 1;
    } while ((count > 0));
    return total;
};
