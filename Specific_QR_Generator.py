import qrcode

def generate_qr_code(data_string, filename):
    """
    Generates a QR code from a given string and saves it as an image file.

    Args:
        data_string (str): The string data to be encoded in the QR code.
        filename (str): The name of the file to save the QR code image as.
    """
    # Create a QR code instance.
    # The `version` parameter controls the size, and `box_size` and `border`
    # control the pixel size of the image.
    qr = qrcode.QRCode(
        version=1,
        error_correction=qrcode.constants.ERROR_CORRECT_L,
        box_size=10,
        border=4,
    )

    # Add the string data to the QR code.
    qr.add_data(data_string)
    qr.make(fit=True)

    # Create the QR code image.
    img = qr.make_image(fill_color="black", back_color="white")

    # Save the QR code image to a file.
    img.save(filename)
    print(f"QR code generated and saved as {filename}")

if __name__ == "__main__":
    # === REPLACE THIS STRING with your own data ===
    my_string = "https://forms.gle/gzE9oPSW4C3chsSr5"
    # ============================================

    output_filename = "TJC_Auditions_2.png"

    # Call the function to generate the QR code.
    generate_qr_code(my_string, output_filename)
