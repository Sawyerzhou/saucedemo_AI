# 项目说明

这是一个自动化测试项目，用于测试 `saucedemo系统`

开发语言使用 `Python`， 测试框架使用 `pytest` ，web自动化使用 `Selenium` 



# 被测系统说明
登录网址是 `https://www.saucedemo.com/`， 页面html内容示例： `ai/webpages/login.html`

登录后，会进入主页 `https://www.saucedemo.com/inventory.html`， 页面html内容示例： `ai/webpages/main.html`

主页及所有项目页展示商品列表，点击可添加进入购物车，点击产品详情可以进入对应产品的详情页，点击菜单栏右上角的购物车按钮可以进入购物车页面，购物车页面可以顺序进入结账页_1,结账页_2，结算完成页

-购物车页面
    网址：`https://www.saucedemo.com/cart.html`
    页面html内容示例：`ai/webpages/mycart.html`

-结账页_1
    网址：`https://www.saucedemo.com/checkout-step-one.html`
    页面html内容示例：`ai/webpages/checkout_one.html`

-结账页_2
    网址：`https://www.saucedemo.com/checkout-step-two.html`
    页面html内容示例：`ai/webpages/checkout_two.html`

-结算完成页
    网址：`https://www.saucedemo.com/checkout-complete.html`
    页面html内容示例：`ai/webpages/checkout_complete.html`


在开发自动化用例时，可以打开保存本地的示例页面文件，了解各个页面元素的位置和属性特征。




# 开发自动化注意点

- 尽量把常用操作封装成类和函数，放到 `lib` 目录下，方便调用。

- Web UI 自动化，使用 `Selenium` 库，已经安装到缺省环境中，不需要额外再安装。

- Web UI 自动化，定位选择元素的信息在 `pageinfo.py` 里面，要尽量使用。

- Web UI 自动化，如果需要查看页面内容，可以使用已经下载的页面html文件，都在 `ai/webpages` 目录下。

- 要尽量利用 已经创建的数据环境（根据 pytest框架 的初始化/清除规则）

- 开发用例自动化时，要注意保留代码文件中原来的用例描述 

- 用例 初始化 和 执行步骤中 创建的数据，在清除操作中要删除




# 用例数据环境说明

hytest框架 通过 目录下的 `__st__.py` 构建该目录下 用例的 数据环境。

本项目 测试用例 有如下 数据环境：



# hytest 自动化测试框架 简介

## 安装、执行

安装 hytest 非常简单，执行如下命令即可：

```
pip install hytest 
```

注意： hytest 需要 Python 3.9 或者 更高版本


执行hytest 自动化之前，需要新建一个 `项目目录` ， 里面创建一个名为   `cases`  的子目录用来存放测试用例代码即可。

运行hytest自动化测试，非常简单，只需要

- 打开命令行窗口

- 进入自动化代码根目录，也就是  `cases 的上层目录` 

- 运行 hytest

运行命令  `hytest` 实际上就是执行如下的命令

```
python -m hytest
```


如果你是苹果Mac系统，可以执行命令

```
python3 -m hytest
```

执行后的命令行窗口界面输出，展示了执行每个用例的结果。

执行自动化，会产生一个 `log` 目录。里面有详细的 `测试日志` 和 `测试报告`。

`测试日志` 是 txt文件。

`测试报告` 是HTML格式的，会自动在浏览器中打开，可以通过右上角的浮动菜单：

- 切换 精简、详细 两种模式
  方便浏览内容
  
- 跳转到下一个、上一个错误
  方便在出现问题是，快速定位到问题所在点


测试报告的语言缺省使用操作系统语言，如果要强制指定，只需要加上 参数 `--lang` 

比如

```py
hytest  --lang=en

或者

python -m hytest  --lang=en
```


如果你不希望执行完测试后，自动打开测试报告，可以使用参数  `--auto_open_report=no` 

如下

```py
hytest --auto_open_report=no
```

关于hytest 命令行的参数使用，后面会有详细讲解，以后如果忘了某个命令参数可以执行  `hytest -h`  来查看参数说明。


以后真正做项目自动化的时候，通常还需要创建一些其他的目录，比如

-  `lib`  目录

   用来存放 测试用例 需要使用的共享代码库。


-  `doc`  目录

   存放 一些说明文档


可以使用命令参数  `--new` 来创建一个 hytest 的自动化项目目录，里面会包含一个cases目录和一个示例代码文件。

比如，执行 

```py
hytest --new auto1
```

就会在当前目录下创建名为   `auto1`  的 项目目录。


