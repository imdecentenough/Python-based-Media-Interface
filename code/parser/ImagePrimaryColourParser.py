# imagePrimaryColourParser.py
# returns the colour that the provided image is dominant in. 

from PIL import Image

def getDomColor(path):
    image = Image.open(path).convert("RGB") # Converts the image into RGB format (#FFFFFF)
    image = image.resize((150, 150), Image.Resampling.LANCZOS)          # resizes it for speed
    palette = image.quantize(colors=1)      # Quantizises it down to 1 colour. 
    domColor = palette.getpalette()[:3]
    domColorTuple = tuple(domColor)
    hexDomColor = "#{:02x}{:02x}{:02x}".format(*domColorTuple)
    return hexDomColor