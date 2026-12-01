// SPDX-License-Identifier: Apache-2.0

public int main() {
    var result = 0;
    switch (1) {
        option 1 {
            var option_value = 23;
            result = option_value;
        }
        default {
            result = 0;
        }
    };
    return result;
};
