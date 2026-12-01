// SPDX-License-Identifier: Apache-2.0

public int main() {
    var result = 0;
    switch (4) {
        option 1, 2 {
            result = 41;
        }
        option 3 if (false) {
            result = 43;
        }
        option 4 {
            result = 44;
        }
        default {
            result = 45;
        }
    };
    return result;
};
