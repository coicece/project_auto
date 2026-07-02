from time import sleep, time
#自动化库
from selenium import webdriver
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.common.exceptions import TimeoutException
from selenium.webdriver.support import expected_conditions as EC
#验证码库
import ddddocr
import re
class WebKeys:
    #初始化（待传参，传浏览器类型）
    def __init__(self,type_):
        self.driver= self.open_browser(type_)
        self.driver.implicitly_wait(5)

    #浏览器传参方法
    def open_browser(self,type_):
        try:
            if type_ == "Chrome":
                service=Service('../chromedriver.exe')
                driver=webdriver.Chrome(service=service)
            else:
                driver=getattr(webdriver,type_.capitalize())
        except:
                driver=webdriver.Chrome()
        return driver 

    #访问url
    def open(self,url):
        self.driver.get(url)

    #定位元素（元素存在等待）
    def locator(self,by,value,timeout=10):
        #presence_of_element_located识别的对象是元组，所以located((by,value))双重括号
        return WebDriverWait(self.driver,timeout).until(EC.presence_of_element_located((by,value)))

    # 元素可视化等待
    def wait_element_visible(self,by,value,timeout=10):
        #visibility_of_element_located识别的对象是元组，所以located((by,value))双重括号
        return WebDriverWait(self.driver,timeout).until(EC.visibility_of_element_located((by,value)))

    #元素可视可点击等待
    def wait_element_clickable(self,by,value,timeout=10):
        # element_to_be_clickable识别的对象是元组，所以clickable((by,value))双重括号
        return WebDriverWait(self.driver,timeout).until(EC.element_to_be_clickable((by,value)))

    #判断页面是否跳转等待(url包含xxx)
    def wait_url_contains(self,text,timeout=10):
         return WebDriverWait(self.driver,timeout).until(EC.url_contains(text))

    #输入（引用可视化等待机制，输入前自动清除输入框内容）
    def input(self,by,value,text,clear=True,timeout=10):
        ele=self.wait_element_visible(by,value,timeout)
        if clear:
            ele.clear()
        ele.send_keys(text)

    #点击
    def click(self,by,value,timeout=10):
        ele=self.wait_element_clickable(by,value,timeout)
        ele.click()

    #获取用于断言的页面文本
    def get_text(self,by,value,timeout=10):
        ele=self.wait_element_visible(by,value,timeout)
        return ele.text


    #关闭
    def quit(self):
        self.driver.quit()

    #强制等待
    def wait(self,time_):
        sleep(int(time_))

    #文本断言
    def assert_text(self,expected,by,value,timeout=10):
        reality=self.get_text(by,value,timeout)
        assert expected==reality,(
        f"预期结果为{expected}，实际结果为{reality}"
        f" {expected}!={reality}"
        )

    #包含文本断言
    def assert_text_contains(self, expected, by, value, timeout=10):
        reality = self.get_text(by, value, timeout)
        assert expected in reality, (
            f"预期文本包含：{expected}，实际文本为：{reality}"
        )

    #清除方法
    def clear(self, by, value, timeout=10):
        ele = self.wait_element_visible(by, value, timeout)
        ele.clear()

    #获取属性方法
    def get_attribute(self, by, value, attr_name, timeout=10):
        ele = self.wait_element_visible(by, value, timeout)
        return ele.get_attribute(attr_name)

    #个位数运算验证码
    def complete_verification(self, code_xpath, input_xpath, login_xpath, max_retry=5):
        """
        完成验证码识别、输入、登录，失败自动刷新重试
        支持个位数算术运算验证码（如 9+6=、5*3=、8/2=）

        :param code_xpath: 验证码图片的xpath
        :param input_xpath: 验证码输入框的xpath
        :param login_xpath: 登录按钮的xpath
        :param max_retry: 最大重试次数
        """
        for attempt in range(max_retry):
            try:
                # ========== 1. 识别个位数算术运算验证码 ==========
                # 等待元素可见且有宽度
                start_time = time()
                while time() - start_time < 10:
                    try:
                        element = self.locator(By.XPATH, code_xpath)
                        if element.is_displayed() and element.size['width'] > 0:
                            break
                    except:
                        pass
                    sleep(0.5)

                sleep(0.5)

                # 截图
                img_bytes = element.screenshot_as_png

                # OCR识别
                ocr = ddddocr.DdddOcr()
                result = ocr.classification(img_bytes)
                print(f"OCR原始结果: {result}")

                # 提取第一个数字（个位数）
                num1_match = re.search(r'(\d)', result)
                if not num1_match:
                    print(f"未识别到第一个数字，重试...")
                    # 刷新验证码
                    try:
                        element.click()
                    except:
                        pass
                    sleep(1)
                    continue
                num1 = int(num1_match.group(1))

                # 提取运算符
                operator = None
                if '+' in result or '加' in result:
                    operator = '+'
                elif '-' in result or '减' in result:
                    operator = '-'
                elif '*' in result or '×' in result or '乘' in result or 'x' in result or 'X' in result:
                    operator = '*'
                elif '/' in result or '÷' in result or '除' in result:
                    operator = '/'

                if not operator:
                    print(f"未识别到运算符，重试...")
                    try:
                        element.click()
                    except:
                        pass
                    sleep(1)
                    continue

                # 提取第二个数字（个位数）
                op_index = -1
                for i, c in enumerate(result):
                    if c in ['+', '-', '*', '×', 'x', 'X', '/', '÷'] or c in ['加', '减', '乘', '除']:
                        op_index = i
                        break

                if op_index >= 0:
                    after_op = result[op_index + 1:]
                    num2_match = re.search(r'(\d)', after_op)
                    if num2_match:
                        num2 = int(num2_match.group(1))
                    else:
                        numbers = re.findall(r'\d', result)
                        if len(numbers) >= 2:
                            num2 = int(numbers[1])
                        else:
                            print(f"未识别到第二个数字，重试...")
                            try:
                                element.click()
                            except:
                                pass
                            sleep(1)
                            continue
                else:
                    numbers = re.findall(r'\d', result)
                    if len(numbers) >= 2:
                        num1 = int(numbers[0])
                        num2 = int(numbers[1])
                    else:
                        print(f"未识别到两个数字，重试...")
                        try:
                            element.click()
                        except:
                            pass
                        sleep(1)
                        continue

                # 计算结果
                if operator == '+':
                    code = str(num1 + num2)
                elif operator == '-':
                    code = str(num1 - num2)
                elif operator == '*':
                    code = str(num1 * num2)
                elif operator == '/':
                    code = str(num1 // num2 if num1 % num2 == 0 else round(num1 / num2))
                else:
                    code = ''

                print(f"算术验证码: {num1}{operator}{num2} = {code}")

                # ========== 2. 输入验证码 ==========
                self.input(By.XPATH, input_xpath, text=code)

                # ========== 3. 点击登录 ==========
                self.click(By.XPATH, login_xpath)

                # ========== 4. 等待页面跳转（最多10秒，替代固定 sleep） ==========
                try:
                    WebDriverWait(self.driver, 5).until(
                        lambda d: "login" not in d.current_url.lower()
                        or "index" in d.current_url.lower()
                    )
                    print(f"✅ 登录成功！共尝试{attempt + 1}次")
                    return True
                except TimeoutException:
                    pass

                # ========== 5. 登录失败，刷新验证码重试 ==========
                print(f"❌ 第{attempt + 1}次登录失败，验证码错误，正在刷新重试...")

                # 点击验证码图片刷新
                try:
                    code_element = self.locator(By.XPATH, code_xpath)
                    code_element.click()
                except:
                    pass

                # 清空验证码输入框
                try:
                    input_element = self.locator(By.XPATH, input_xpath)
                    input_element.clear()
                except:
                    pass

                sleep(1)

            except Exception as e:
                print(f"验证码识别出错: {e}")
                # 刷新验证码重试
                try:
                    refresh_element = self.locator(By.XPATH, code_xpath)
                    refresh_element.click()
                except:
                    pass
                sleep(1)

        print(f"❌ 验证码已重试{max_retry}次，登录失败")
        return False


#防止别的文件引用时自动化执行
if __name__ == "__main__":
     driver=WebKeys('Chrome')
     driver.open('https://wbtest.jkoffer.com/')
     driver.wait(1)
     driver.input(By.XPATH,"//input[@placeholder='账号']",text='guohouyong')
     driver.input(By.XPATH,"//input[@placeholder='密码']",text='123456@asd')
     # driver.input(By.XPATH,"//input[@placeholder='验证码']",text=driver.get_code(By.XPATH,"//div[@class='login-code']//img[@class='login-code-img']"))
     # driver.click(By.XPATH,"//button[@class='el-button btncls el-button--primary el-button--medium']")
     # 调用完成验证码函数
     # 调用
     driver.complete_verification(
     code_xpath="//div[@class='login-code']//img[@class='login-code-img']",
     input_xpath="//input[@placeholder='验证码']",
     login_xpath="//button[@class='el-button btncls el-button--primary el-button--medium']"
)



















