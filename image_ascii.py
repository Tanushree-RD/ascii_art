from PIL import Image, ImageOps, ImageEnhance

ASCII = " .:-=+*#%@"

def resize(img, new_width=320):
    w, h = img.size
    ratio = h / w
    new_height = int(new_width * ratio * 0.5)
    return img.resize((new_width, new_height))

def enhance(img):
    img = ImageOps.autocontrast(img)      # HUGE improvement
    enhancer = ImageEnhance.Contrast(img)
    img = enhancer.enhance(1.5)           # tune 1.2–2.0
    return img

def convert(img):
    pixels = list(img.getdata())
    chars = "".join([ASCII[pixel * len(ASCII)//256] for pixel in pixels])
    width = img.width
    return [chars[i:i+width] for i in range(0, len(chars), width)]


path = input("Enter image: ")
width = int(input("Width (try 300-360): "))

image = Image.open(path)
image = resize(image, width)
image = image.convert("L")

image = enhance(image)

ascii_img = convert(image)

for line in ascii_img:
    print(line)