#!/usr/bin/env python
# -*- coding: utf-8 -*-
# @File  : run.py
# @Author: y1wanghui@163.com
# @Date  : 2018/8/31
# @Desc  : 启动文件保证运行了 ProxyPool代理池获取代理

from SougouWeixin.spider import Spider

if __name__ == '__main__':
    spider = Spider()
    spider.run()
