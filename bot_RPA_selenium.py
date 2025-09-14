from selenium import webdriver
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.common.by import By
from selenium.webdriver.common.keys import Keys
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from faker import Faker
import time
import os
from dotenv import load_dotenv
import csv
from datetime import datetime

load_dotenv(dotenv_path='config.env')
CHROMEDRIVER_PATH=os.getenv("CHROMEDRIVER_PATH")
URL_SITE=os.getenv("URL_SITE")


fake=Faker()

def setup_driver():
    service=Service(executable_path=CHROMEDRIVER_PATH)
    driver=webdriver.Chrome(service=service)
    driver.maximize_window()   
    return driver

#datos falsos con faker
def fake_data():
    full_name=fake.name()
    first_name=full_name.split(' ')[0]
    last_name=full_name.split(' ')[1]
    email=fake.email()
    password=fake.password(length=10, special_chars=True, digits=True, upper_case=True, lower_case=True)
    day=str(fake.random_int(min=1, max=28))
    months=['January', 'February', 'March', 'April', 'May', 'June', 'July', 'August', 'September', 'October', 'November', 'December']
    year=str(fake.random_int(min=1997, max=2008))
    company=fake.company()
    address=fake.street_address()
    country=['India', 'United States', 'Canada', 'Australia', 'Israel','New Zealand', 'United Kingdom']
    state=fake.state()
    city=fake.city()
    zipcode=fake.postcode()
    mobile_number=fake.msisdn()[0:10]
    return {
        "full_name": full_name,
        "first_name": first_name,
        "last_name": last_name,
        "email": email,
        "password": password,
        "day": day,
        "months": months,
        "year": year,
        "company": company,
        "address": address,
        "country": country,
        "state": state,
        "city": city,
        "zipcode": zipcode,
        "mobile_number": mobile_number
    }




#primer pagina
def formulario_pagina1(driver, user):
    WebDriverWait(driver,30).until(EC.presence_of_element_located((By.XPATH,"//*[@id='form']/div/div/div[3]/div/form/input[2]")))
    input_element_name=driver.find_element(By.XPATH,"//*[@id='form']/div/div/div[3]/div/form/input[2]")
    input_element_name.send_keys(user["full_name"])
    input_element_email=driver.find_element(By.XPATH,"//*[@id='form']/div/div/div[3]/div/form/input[3]")
    input_element_email.send_keys(user['email']+Keys.ENTER)

#segunda pagina
def formulario_pagina2(driver, user):
    WebDriverWait(driver,30).until(EC.presence_of_element_located((By.CLASS_NAME,"login-form")))


    driver.find_element(By.ID,"uniform-id_gender1").click()

    input_element_password=driver.find_element(By.ID,"password")
    input_element_password.send_keys(user['password'])

    selector_element_day=driver.find_element(By.ID,"days")
    selector_element_day.send_keys(user['day'])

    selector_element_month=driver.find_element(By.ID,"months")
    selector_element_month.send_keys(user['months'][fake.random_int(min=0, max=11)])

    selector_element_years=driver.find_element(By.ID,"years")
    selector_element_years.send_keys(user['year'])

    input_element_firtsname=driver.find_element(By.ID,"first_name")
    input_element_firtsname.send_keys(user['first_name'])

    input_element_lastname=driver.find_element(By.ID,"last_name")
    input_element_lastname.send_keys(user['last_name'])

    input_element_company=driver.find_element(By.ID,"company")
    input_element_company.send_keys(user['company'])

    input_element_address1=driver.find_element(By.ID,"address1")
    input_element_address1.send_keys(user['address']) 

    select_element_country=driver.find_element(By.ID,"country")
    #select_element_country.click()
    select_element_country.send_keys(user['country'][fake.random_int(min=0, max=6)])

    input_element_state=driver.find_element(By.ID,"state")
    input_element_state.send_keys(user['state'])

    input_element_city=driver.find_element(By.ID,"city")
    input_element_city.send_keys(user['city'])

    input_element_zipcode=driver.find_element(By.XPATH,"//*[@id='zipcode']")
    input_element_zipcode.send_keys(user['zipcode'])

    input_element_mobile_number=driver.find_element(By.XPATH,"//*[@id='mobile_number']")
    input_element_mobile_number.send_keys(user['mobile_number']+Keys.ENTER)

#tercer pagina
def continue_button(driver):
    WebDriverWait(driver,30).until(EC.presence_of_element_located((By.XPATH,"//a[@data-qa='continue-button']")))
    button_element_continue=driver.find_element(By.XPATH,"//a[@data-qa='continue-button']")
    button_element_continue.click()

#cuarta pagina
def logout_button(driver):
    WebDriverWait(driver,30).until(EC.presence_of_element_located((By.LINK_TEXT,"Logout")))
    logout_button = driver.find_element(By.LINK_TEXT, "Logout")
    logout_button.click()

def write_csv(user, filename='users.csv'):
    fieldnames = ['full_name','first_name','last_name','email','password',
                  'day','year','company','address','state','city','zipcode','mobile_number']
    
    user_filtered = {key: user[key] for key in fieldnames if key in user}

    with open(filename, mode="a", newline="", encoding="utf-8") as file:
        writer = csv.DictWriter(file, fieldnames=fieldnames)
        if file.tell() == 0:
            writer.writeheader()
        writer.writerow(user_filtered)

def main():
    driver=setup_driver()
    count=0
    for _ in range(5):
        count+=1
        driver.get(URL_SITE)
        user=fake_data()
        formulario_pagina1(driver, user)
        formulario_pagina2(driver, user)
        continue_button(driver)
        logout_button(driver)
        write_csv(user)
    time.sleep(5)
    driver.quit()
    print(f'Se han creado {count} usuarios')

if __name__=='__main__':
    main()
