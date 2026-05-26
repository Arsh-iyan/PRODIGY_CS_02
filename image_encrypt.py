from PIL import Image
import os


def encrypt_image(image_path, key):
    """
    Encrypts an image by applying XOR operation on each pixel value using the key.

    Parameters:
        image_path : Path to the original image
        key        : Integer key (1-255) used for encryption

    Returns:
        Saves the encrypted image and returns the output path
    """
   
    img = Image.open(image_path)


    img = img.convert('RGB')


    pixels = list(img.getdata())


    encrypted_pixels = []
    for r, g, b in pixels:
        new_r = r ^ key   # XOR with key
        new_g = g ^ key
        new_b = b ^ key
        encrypted_pixels.append((new_r, new_g, new_b))

    # Create a new image with encrypted pixels
    encrypted_img = Image.new('RGB', img.size)
    encrypted_img.putdata(encrypted_pixels)

    # Save the encrypted image
    folder = os.path.dirname(image_path)
    filename = os.path.splitext(os.path.basename(image_path))[0]
    output_path = os.path.join(folder, f"{filename}_encrypted.png")
    encrypted_img.save(output_path)

    return output_path


def decrypt_image(image_path, key):
    """
    Decrypts an encrypted image using the same key.
    XOR is reversible so we apply the same operation to decrypt!

    Parameters:
        image_path : Path to the encrypted image
        key        : Same integer key used during encryption

    Returns:
        Saves the decrypted image and returns the output path
    """
    # Open the encrypted image
    img = Image.open(image_path)
    img = img.convert('RGB')

    pixels = list(img.getdata())

    # Apply XOR again with the same key to reverse encryption
    decrypted_pixels = []
    for r, g, b in pixels:
        new_r = r ^ key
        new_g = g ^ key
        new_b = b ^ key
        decrypted_pixels.append((new_r, new_g, new_b))

    # Create decrypted image
    decrypted_img = Image.new('RGB', img.size)
    decrypted_img.putdata(decrypted_pixels)

    # Save the decrypted image
    folder = os.path.dirname(image_path)
    filename = os.path.splitext(os.path.basename(image_path))[0]
    output_path = os.path.join(folder, f"{filename}_decrypted.png")
    decrypted_img.save(output_path)

    return output_path


def get_valid_key():
    """Keeps asking until user enters a valid key between 1 and 255."""
    while True:
        try:
            key = int(input("Enter encryption key (1-255): "))
            if 1 <= key <= 255:
                return key
            else:
                print("❌ Key must be between 1 and 255!\n")
        except ValueError:
            print("❌ Invalid input! Please enter a number.\n")


def get_valid_path(prompt):
    """Keeps asking until user enters a valid file path."""
    while True:
        path = input(prompt).strip()
        if os.path.exists(path):
            return path
        else:
            print(f"❌ File not found: {path}")
            print("   Please enter the correct path.\n")


def main():
    print("=" * 50)
    print("    🔐 Image Encryption Tool")
    print("    Pixel Manipulation using XOR")
    print("=" * 50)

    while True:
        print()
        print("What do you want to do?")
        print("  1 → Encrypt an image")
        print("  2 → Decrypt an image")
        print("  3 → Exit")
        print()

        choice = input("Enter choice (1/2/3): ").strip()

        if choice == '1':
            print()
            # Get image path
            image_path = get_valid_path("Enter path to your image (e.g. C:/Users/You/photo.jpg): ")

            # Get key
            key = get_valid_key()

            print()
            print("⏳ Encrypting image...")
            output = encrypt_image(image_path, key)

            print()
            print("-" * 50)
            print(f"  ✅ Image encrypted successfully!")
            print(f"  🔑 Key used    : {key}")
            print(f"  📁 Saved at    : {output}")
            print(f"  ⚠️  Remember your key to decrypt later!")
            print("-" * 50)

        elif choice == '2':
            print()
            # Get encrypted image path
            image_path = get_valid_path("Enter path to encrypted image: ")

            # Get key
            key = get_valid_key()

            print()
            print("⏳ Decrypting image...")
            output = decrypt_image(image_path, key)

            print()
            print("-" * 50)
            print(f"  ✅ Image decrypted successfully!")
            print(f"  🔑 Key used    : {key}")
            print(f"  📁 Saved at    : {output}")
            print("-" * 50)

        elif choice == '3':
            print()
            print("Thanks for using Image Encryption Tool! Goodbye 👋")
            break

        else:
            print("❌ Invalid choice! Please enter 1, 2 or 3.")

        print()
        again = input("Do you want to do another operation? (Y/N): ").strip().upper()
        if again != 'Y':
            print()
            print("Thanks for using Image Encryption Tool! Goodbye 👋")
            break


if __name__ == "__main__":
    main()
