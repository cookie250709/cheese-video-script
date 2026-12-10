# coding: utf-8
import unittest
from check import check
class Test(unittest.TestCase):
 def c(self,a,b,**kw):return check(dict(source=a,draft=b,**kw))
 def test_number(self):self.assertFalse(self.c('十二张，一点五秒，百分之二十','12张，1.5秒，20%')['number_counts'])
 def test_date(self):self.assertFalse(self.c('二〇二五年，三千零五条','2025年，3005条')['number_counts'])
 def test_money(self):self.assertFalse(self.c('1.2万元','12,000元')['number_counts'])
 def test_unit(self):self.assertTrue(self.c('三分钟','3秒')['number_counts'])
 def test_count(self):self.assertEqual(self.c('入场1.5秒，出场1.5秒','入场1.5秒')['number_counts']['1.5秒'],[2,1])
 def test_order(self):self.assertTrue(self.c('','上传再选择',ordered=[['选择','上传']])['order_review'])
 def test_repeat(self):self.assertFalse(self.c('','导出再选再导出',ordered=[['选','导出']])['order_review'])
 def test_literal(self):self.assertEqual(self.c('','测试',required=['品牌合作'])['missing_literal'],['品牌合作'])
 def test_scope(self):self.assertIn('内测',self.c('仅限内测','大家都能用')['qualifier_counts'])
 def test_custom(self):self.assertIn('受邀',self.c('受邀','开放',watch=['受邀'])['qualifier_counts'])
 def test_time(self):self.assertEqual(self.c('','好'*240,speed=240,pause=8)['rough_seconds'],[68])
 def test_empty(self):self.assertRaises(ValueError,self.c,'',' ')
 def test_speed(self):self.assertRaises(ValueError,self.c,'','好',speed=0)
 def test_context(self):self.assertIn('七月',self.c('七月有12条','八月有12条')['source_numbers'][-1]['context'])
 def test_rate(self):self.assertTrue(self.c('1GB/s','1GB')['number_counts'])
 def test_repeated_step(self):self.assertTrue(self.c('','上传',ordered=[['上传','上传']])['order_review'])
 def test_asr(self):self.assertFalse(self.c('','〔品牌待核〕',required=['〔品牌待核〕'])['missing_literal'])
 def test_reject_string(self):self.assertRaises(ValueError,self.c,'','好',required='某品牌')
if __name__=='__main__':unittest.main()
