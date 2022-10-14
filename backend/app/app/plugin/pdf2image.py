from pdf2image import convert_from_bytes


def convert_pdf_to_image(
    pdf_bytes: bytes, output_folder="./images", filename="test.pdf", format="jpg"
) -> None:
    convert_from_bytes(
        pdf_bytes,
        output_folder=output_folder,
        fmt=format,
        output_file=filename,
    )

    return
