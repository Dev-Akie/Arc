// SPDX-License-Identifier: Apache-2.0

public int main() {
    var result = 0;
    switch (1) {
        option 1 {
            switch (2) {
                option 2 {
                    result = 112;
                }
                default {
                    result = 113;
                }
            };
        }
        default {
            result = 114;
        }
    };
    return result;
};
