class NonBlankString:
    """描述符：实现字段非空字符串验证"""
    def __init__(self, field_name):
        self.field_name = field_name

    def __get__(self, instance, owner):
        if instance is None:
            return self
        return getattr(instance, f"_{self.field_name}")

    def __set__(self, instance, value):
        if not isinstance(value, str):
            raise ValueError(f"{self.field_name} 必须是字符串类型")
        if not value.strip():
            raise ValueError(f"{self.field_name} 不能为空字符串")
        setattr(instance, f"_{self.field_name}", value)


class PositiveInt:
    """描述符：实现字段正整数验证"""
    def __init__(self, field_name):
        self.field_name = field_name

    def __get__(self, instance, owner):
        if instance is None:
            return self
        return getattr(instance, f"_{self.field_name}")

    def __set__(self, instance, value):
        if not isinstance(value, int):
            raise ValueError(f"{self.field_name} 必须是整数类型")
        if value <= 0:
            raise ValueError(f"{self.field_name} 必须是正整数")
        setattr(instance, f"_{self.field_name}", value)


class EntityMeta(type):
    """元类：强制所有模型子类必须定义 table_name 类属性"""
    def __new__(cls, name, bases, attrs):
        # 跳过基类 Entity 本身
        if name != 'Entity':
            if 'table_name' not in attrs:
                raise TypeError(f"模型类 {name} 必须定义 table_name 类属性")
        return super().__new__(cls, name, bases, attrs)


class Entity(metaclass=EntityMeta):
    """基础模型类"""
    def __init__(self, **kwargs):
        for key, value in kwargs.items():
            setattr(self, key, value)

    def __repr__(self):
        attrs = []
        for key, value in self.__dict__.items():
            attrs.append(f"{key[1:]}={value!r}")
        return f"{self.__class__.__name__}({', '.join(attrs)})"


class User(Entity):
    """User 模型类"""
    table_name = 'user'
    id = PositiveInt('id')
    name = NonBlankString('name')


if __name__ == '__main__':
    print("=" * 50)
    print("演示1：正常实例化与赋值")
    print("=" * 50)
    try:
        user = User(id=1, name='John')
        print(f"创建用户: {user}")
        print(f"访问属性: id={user.id}, name={user.name}")
        
        # 修改属性
        user.name = 'John Doe'
        print(f"修改姓名后: {user}")
        
        # 检查内部存储
        print(f"内部存储: _id={user._id}, _name={user._name}")
    except Exception as e:
        print(f"错误: {e}")

    print()
    print("=" * 50)
    print("演示2：验证 PositiveInt 描述符")
    print("=" * 50)
    
    # 测试非整数
    try:
        user2 = User(id='1', name='Alice')
    except ValueError as e:
        print(f"传入字符串 '1' 作为 id: {e}")
    
    # 测试负整数
    try:
        user3 = User(id=-1, name='Bob')
    except ValueError as e:
        print(f"传入 -1 作为 id: {e}")
    
    # 测试 0
    try:
        user4 = User(id=0, name='Charlie')
    except ValueError as e:
        print(f"传入 0 作为 id: {e}")

    print()
    print("=" * 50)
    print("演示3：验证 NonBlankString 描述符")
    print("=" * 50)
    
    # 测试非字符串
    try:
        user5 = User(id=2, name=123)
    except ValueError as e:
        print(f"传入整数 123 作为 name: {e}")
    
    # 测试空字符串
    try:
        user6 = User(id=2, name='')
    except ValueError as e:
        print(f"传入空字符串作为 name: {e}")
    
    # 测试只有空格的字符串
    try:
        user7 = User(id=2, name='   ')
    except ValueError as e:
        print(f"传入只有空格的字符串作为 name: {e}")

    print()
    print("=" * 50)
    print("演示4：验证元类强制 table_name")
    print("=" * 50)
    
    try:
        class MissingTable(Entity):
            id = PositiveInt('id')
            name = NonBlankString('name')
        # 尝试实例化
        obj = MissingTable(id=1, name='test')
    except TypeError as e:
        print(f"创建没有 table_name 的模型类: {e}")

    print()
    print("=" * 50)
    print("所有演示完成")
    print("=" * 50)