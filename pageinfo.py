from selenium.webdriver.common.by import By

urlprefix = 'https://www.saucedemo.com'

class 登录页面:
    url = 'https://www.saucedemo.com'
    downloaded_html = 'ai/webpages/login.html'
    class 用户名输入框:
        locator = By.ID, 'user-name'
    class 密码输入框:
        locator = By.ID, 'password'
    class 登录按钮:
        locator = By.CSS_SELECTOR, 'input[type="submit"]'

class 主页:
    url = '/inventory.html'
    downloaded_html = 'ai/webpages/main.html'

    class 购物车:
        locator = By.CLASS_NAME, 'shopping_cart_link'

    class 左边菜单:
        locator = By.CSS_SELECTOR, '[data-test="open-menu"]'
        class 所有项目:
            locator = By.ID, 'inventory_sidebar_link'
        class 关于:
            locator = By.ID, 'about_sidebar_link'
        class 注销:
            locator = By.ID, 'logout_sidebar_link'
        class 重置应用程序状态:
            locator = By.ID, 'reset_sidebar_link'

    class 添加到购物车:
        locator = By.CSS_SELECTOR, 'button.btn_inventory'
    class 从购物车移除:
        locator = By.CSS_SELECTOR, 'button.btn_remove'

    class 产品详情页:
        locator = By.CSS_SELECTOR, '.inventory_details'
        class 返回产品列表:
            locator = By.CSS_SELECTOR, 'button.btn_back'
        class 移除:
            locator = By.CSS_SELECTOR, 'button.btn_remove'

    class 排序选择框:
        locator = By.CSS_SELECTOR, 'select.product_sort_container'
        class 选择框展开:
            locator = By.CSS_SELECTOR, '.select_container'
            class 姓名A到Z:
                可见依赖 = "先点击上层选择框展开"
                locator = By.CSS_SELECTOR, 'option[value="az"]'
            class 姓名Z到A:
                可见依赖 = "先点击上层选择框展开"
                locator = By.CSS_SELECTOR, 'option[value="za"]'
            class 价格低到高:
                可见依赖 = "先点击上层选择框展开"
                locator = By.CSS_SELECTOR, 'option[value="lohi"]'
            class 价格高到低:
                可见依赖 = "先点击上层选择框展开"
                locator = By.CSS_SELECTOR, 'option[value="hilo"]'

class 购物车页面:
    url = '/cart.html'
    downloaded_html = 'ai/webpages/mycart.html'

    class 继续购物:
        locator = By.ID, 'continue-shopping'
    class 结账:
        locator = By.ID, 'checkout'

class 结账页_1:
    url = '/checkout-step-one.html'
    downloaded_html = 'ai/webpages/checkout_one.html'

    class 名:
        locator = By.ID, 'first-name'
    class 姓:
        locator = By.ID, 'last-name'
    class 邮编:
        locator = By.ID, 'postal-code'
    class 取消:
        locator = By.ID, 'cancel'
    class 继续:
        locator = By.ID, 'continue'

class 结账页_2:
    url = '/checkout-step-two.html'
    downloaded_html = 'ai/webpages/checkout_two.html'

    class 取消:
        locator = By.ID, 'cancel'
    class 完成:
        locator = By.ID, 'finish'

class 结算完成页:
    url = '/checkout-complete.html'
    downloaded_html = 'ai/webpages/checkout_complete.html'

    class 返回主页:
        locator = By.ID, 'back-to-products'

class X跳转:
    locator = By.CSS_SELECTOR, '[data-test="social-twitter"]'

class facebook跳转:
    locator = By.CSS_SELECTOR, '[data-test="social-facebook"]'

class linkedin跳转:
    locator = By.CSS_SELECTOR, '[data-test="social-linkedin"]'
