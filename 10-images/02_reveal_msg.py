from PIL import Image

def set_opacity(img, alpha=256):
    if img.mode != 'RGBA':
        img.convert('RGBA')
    img.putalpha(alpha)

    return img

folder_path_rel = "10-images/"

matrix = Image.open(folder_path_rel+"word_matrix.png")
mask = Image.open(folder_path_rel+"mask.png")
mask = mask.resize(matrix.size)
set_opacity(mask, 128)
matrix.paste(im=mask, box=(0,0), mask=mask)
matrix.save(folder_path_rel+"word_matrix_solved.png")
secret = matrix = Image.open(folder_path_rel+"word_matrix_solved.png")
secret.show()