public int main() {
    int[] values = [1, 2];
    repeat each item in values {
        print(item);
    };
    repeat each (index, item) in values {
        print(index);
        print(item);
    };
    return 0;
};
