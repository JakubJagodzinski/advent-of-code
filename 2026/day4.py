def load_barcodes():
    barcodes = open("inputs/day4.txt", "rt").readlines()
    barcodes = [row.strip() for row in barcodes]
    return barcodes


def count_barcodes_cost(barcodes):
    total_cost = 0

    for barcode in barcodes:
        for instructions_length in range(1, len(barcode) + 1):
            if check_barcode(barcode, instructions_length):
                total_cost += instructions_length
                break

    return total_cost


def check_barcode(barcode, instructions_length):
    colors = ['?' for _ in range(instructions_length)]

    for i in range(len(barcode)):
        if colors[i % instructions_length] == '?':
            colors[i % instructions_length] = barcode[i]
            continue

        if colors[i % instructions_length] != barcode[i] and barcode[i] != '?':
            return False

    return True


def main():
    barcodes = load_barcodes()

    print("PART ONE")
    print(count_barcodes_cost(barcodes))

    print("PART TWO")
    print(count_barcodes_cost(["".join(barcodes)]))


if __name__ == '__main__':
    main()
