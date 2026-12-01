// SPDX-License-Identifier: Apache-2.0

public int main() {
    var result = 0;
    switch (0) {
        option 1 {
            result = 141;
        }
        default {
            if (true) {
                result = 14;
            } else {
                result = 142;
            };
        }
    };
    return result;
};
