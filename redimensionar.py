import numpy as np
import matplotlib.pyplot as plt
from PIL import Image

# Carrega a imagem (exemplo: lena.png)
img_colorida = np.array(Image.open('lena.png'))

# Converte para níveis de cinza usando média ponderada dos canais RGB
# Fórmula clássica: 0.299*R + 0.587*G + 0.114*B
img_cinza = np.dot(img_colorida[...,:3], [0.299, 0.587, 0.114])

# Define o limiar (threshold) para binarização
limiar = 127
img_binaria = (img_cinza > limiar) * 255  # pixels acima do limiar ficam brancos

# Exibe as imagens
plt.figure(figsize=(12,4))
plt.subplot(1,3,1)
plt.title('Imagem Colorida')
plt.imshow(img_colorida)
plt.axis('off')

plt.subplot(1,3,2)
plt.title('Imagem em Cinza')
plt.imshow(img_cinza, cmap='gray')
plt.axis('off')

plt.subplot(1,3,3)
plt.title('Imagem Binária')
plt.imshow(img_binaria, cmap='gray')
plt.axis('off')

plt.show()
