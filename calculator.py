class MetricCalculator:
    def __init__(self):
        self.results = []
    
    def calculate_mean(self, data):
        """
        计算给定数据的平均值

        Args:
            data:给定的数据
        
        Return: 数据的平均值(float)
        """
        if not data:
            raise ValueError("数据不能为空")
        if not all(isinstance(x, (int, float)) for x in data):
            raise ValueError("数据必须为数字类型")
        return sum(data) / len(data)
    
    def calculate_accuracy(self, y_true, y_pred):
        """
        计算分类准确率

        Args:
            y_true: 数据中真实的y值
            y_pred: 模型预测的y值

        Return: 模型准确率(float)
        """
        if len(y_true) != len(y_pred):
            raise ValueError("真实标签和预测标签长度必须相同")
        if not y_true:
            raise ValueError("标签数据不能为空")
        
        correct = sum(1 for t, p in zip(y_true, y_pred) if t == p)
        return correct / len(y_true)
    
    def add_metric(self, name, value):
        """
        添加度量结果

        Args:
            name:度量的名称
            value:度量的大小

        Return: 没有返回值
        """
        if not isinstance(name, str):
            raise ValueError("度量名称必须是字符串")
        if not isinstance(value, (int, float)):
            raise ValueError("度量值必须是数字")
        self.results.append((name, value))
    
    def get_results(self):
        """
        获取所有度量结果

        Args:无参数

        Return: 一个包含所有度量的list
        """
        return self.results.copy() # 返回副本避免外部修改从而确保数据安全
