
def crcDivision(data, generator):
    data = list(data)
    dataLen = len(data)
    genLen = len(generator)

    for i in range(dataLen - genLen + 1):
        if data[i] == '1':
            for j in range(genLen):
                data[i + j] = (
                    '0' if data[i + j] == generator[j] else '1'
                )

    return ''.join(data)


def main():
    generator = input("Enter the generation polynomial:\n")
    genLen = len(generator)

    print("Generator polynomial is CRC-CCITT:", generator)

    message = input("Enter the message:\n")
    msgLen = len(message)

    temp = message + '0' * (genLen - 1)

    print("\nMessage polynomial appended with zeros:")
    print(temp)

    temp = crcDivision(temp, generator)

    checksum = temp[msgLen:]

    print("Checksum (remainder):")
    print(checksum)

    transmitted = message + checksum

    print("\nMessage with checksum appended:")
    print(transmitted)

    received = input("Enter the received message:\n")

    temp = crcDivision(received, generator)

    remainder = temp[len(received) - genLen + 1:]

    if all(bit == '0' for bit in remainder):
        print("Received polynomial is error-free")
    else:
        print("Received polynomial contains error")


if __name__ == "__main__":
    main()
