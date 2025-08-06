from selenium import webdriver
from selenium.webdriver.common.by import By
import time

navegador = webdriver.Chrome()


navegador.get("https://books.toscrape.com")


livros = navegador.find_elements(By.CSS_SELECTOR, ".product_pod")[:5]

for livro in livros:

    titulo = livro.find_element(By.CSS_SELECTOR, "h3 a").get_attribute("title")
    preco = livro.find_element(By.CSS_SELECTOR, ".price_color").text
    print(f"Título: {titulo} | Preço: {preco}")

time.sleep(5)
navegador.quit()
