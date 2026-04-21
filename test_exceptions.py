import unittest
from orm import User, Entity, EntityMeta, PositiveInt, NonBlankString


class TestPositiveIntDescriptor(unittest.TestCase):
    """测试 PositiveInt 描述符的异常抛出"""
    
    def test_negative_int_raises_error(self):
        """测试给 id 赋负值"""
        print("\n测试1: 给 id 赋负值")
        with self.assertRaises(ValueError) as context:
            user = User(id=-1, name='John')
        print(f"  成功捕获异常: {context.exception}")
        self.assertIn("必须是正整数", str(context.exception))
    
    def test_zero_raises_error(self):
        """测试给 id 赋 0"""
        print("\n测试2: 给 id 赋 0")
        with self.assertRaises(ValueError) as context:
            user = User(id=0, name='John')
        print(f"  成功捕获异常: {context.exception}")
        self.assertIn("必须是正整数", str(context.exception))
    
    def test_non_int_raises_error(self):
        """测试给 id 赋非整数"""
        print("\n测试3: 给 id 赋字符串 '1'")
        with self.assertRaises(ValueError) as context:
            user = User(id='1', name='John')
        print(f"  成功捕获异常: {context.exception}")
        self.assertIn("必须是整数类型", str(context.exception))
    
    def test_modify_to_negative(self):
        """测试修改 id 为负值"""
        print("\n测试4: 修改 id 为负值")
        user = User(id=1, name='John')
        with self.assertRaises(ValueError) as context:
            user.id = -5
        print(f"  成功捕获异常: {context.exception}")
        self.assertIn("必须是正整数", str(context.exception))
        # 验证原值未被修改
        self.assertEqual(user.id, 1)


class TestNonBlankStringDescriptor(unittest.TestCase):
    """测试 NonBlankString 描述符的异常抛出"""
    
    def test_empty_string_raises_error(self):
        """测试给 name 赋空字符串"""
        print("\n测试5: 给 name 赋空字符串")
        with self.assertRaises(ValueError) as context:
            user = User(id=1, name='')
        print(f"  成功捕获异常: {context.exception}")
        self.assertIn("不能为空字符串", str(context.exception))
    
    def test_whitespace_string_raises_error(self):
        """测试给 name 赋只有空格的字符串"""
        print("\n测试6: 给 name 赋只有空格的字符串")
        with self.assertRaises(ValueError) as context:
            user = User(id=1, name='   ')
        print(f"  成功捕获异常: {context.exception}")
        self.assertIn("不能为空字符串", str(context.exception))
    
    def test_non_string_raises_error(self):
        """测试给 name 赋非字符串"""
        print("\n测试7: 给 name 赋整数 123")
        with self.assertRaises(ValueError) as context:
            user = User(id=1, name=123)
        print(f"  成功捕获异常: {context.exception}")
        self.assertIn("必须是字符串类型", str(context.exception))
    
    def test_modify_to_empty(self):
        """测试修改 name 为空字符串"""
        print("\n测试8: 修改 name 为空字符串")
        user = User(id=1, name='John')
        with self.assertRaises(ValueError) as context:
            user.name = ''
        print(f"  成功捕获异常: {context.exception}")
        self.assertIn("不能为空字符串", str(context.exception))
        # 验证原值未被修改
        self.assertEqual(user.name, 'John')


class TestEntityMeta(unittest.TestCase):
    """测试元类 EntityMeta 的约束"""
    
    def test_missing_table_name_raises_error(self):
        """测试创建没有 table_name 的模型类"""
        print("\n测试9: 创建没有 table_name 的模型类")
        with self.assertRaises(TypeError) as context:
            class InvalidModel(Entity):
                id = PositiveInt('id')
                name = NonBlankString('name')
        print(f"  成功捕获异常: {context.exception}")
        self.assertIn("必须定义 table_name 类属性", str(context.exception))


class TestValidCases(unittest.TestCase):
    """测试合法用例"""
    
    def test_valid_user_creation(self):
        """测试合法的 User 实例创建"""
        print("\n测试10: 合法的 User 实例创建")
        user = User(id=1, name='Alice')
        print(f"  创建成功: {user}")
        self.assertEqual(user.id, 1)
        self.assertEqual(user.name, 'Alice')
        # 验证内部存储
        self.assertEqual(user._id, 1)
        self.assertEqual(user._name, 'Alice')
    
    def test_valid_modification(self):
        """测试合法的属性修改"""
        print("\n测试11: 合法的属性修改")
        user = User(id=1, name='Alice')
        user.id = 2
        user.name = 'Bob'
        print(f"  修改成功: {user}")
        self.assertEqual(user.id, 2)
        self.assertEqual(user.name, 'Bob')


if __name__ == '__main__':
    print("=" * 70)
    print("开始运行异常测试验证")
    print("=" * 70)
    unittest.main(verbosity=2)