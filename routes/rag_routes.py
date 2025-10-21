from flask import Blueprint, request, jsonify
import os
import dashscope  # 阿里云官方SDK
from dotenv import load_dotenv

# 初始化蓝图
rag_bp = Blueprint('rag', __name__, url_prefix='/api/rag')
load_dotenv()  # 加载.env环境变量

@rag_bp.route('/query', methods=['POST'])
def rag_query():
    try:
        # 1. 解析前端请求
        request_data = request.json
        if not request_data or 'message' not in request_data:
            return jsonify({'error': '请求缺少message字段'}), 400
        
        user_message = request_data['message'].strip()
        if not user_message:
            return jsonify({'error': '问题内容不能为空'}), 400

        # 2. 加载并验证环境变量
        api_key = os.getenv("ALIYUN_API_KEY")
        knowledge_id = os.getenv("ALIYUN_KNOWLEDGE_ID")
        
        # 打印配置信息（调试用）
        print(f"API_KEY加载状态: {'成功' if api_key else '失败'}")
        print(f"KNOWLEDGE_ID加载状态: {'成功' if knowledge_id else '失败'}")
        
        if not api_key or not knowledge_id:
            return jsonify({'error': '阿里云API配置不完整（检查.env文件）'}), 500

        # 3. 配置阿里云SDK
        dashscope.api_key = api_key

        # 4. 调用RAG接口（移除task参数，适配SDK最新版本）
        print(f"开始调用RAG接口，问题: {user_message}")
        response = dashscope.Generation.call(
            model="qwen-plus",  # 模型名称（必填）
            messages=[
                {"role": "user", "content": f"""请参考下面数据：区域信息：id	name	lng	lat	create_time
1	成都	104.066	30.5723	2025-08-14 18:18:43
2	贵阳	106.713	26.5784	2025-08-14 18:18:43
案例信息：
id	case_id	gender	age_months	region_id	test_date	result	device_id	details	create_time

1	08141013_001	男	19	1	2025-07-29	87% 概率患有 ASD	DEVICE_ASD_001	姓名: Zhang Tao; 操作：模型更新 ASD_v0.13	2025-08-14 18:18:43

2	08141013_002	男	6	1	2025-08-11	26% 概率患有 ASD	DEVICE_ASD_001	姓名: Liu Yang; 操作：模型更新 ASD_v0.13	2025-08-14 18:18:43

3	08141013_003	男	15	1	2025-08-10	13% 概率患有 ASD	DEVICE_ASD_001	姓名: Wu Bin; 操作：模型更新 ASD_v0.13	2025-08-14 18:18:43

4	08141013_004	男	23	1	2025-07-10	75% 概率患有 ASD	DEVICE_ASD_001	姓名: Chen Yang; 操作：模型更新 ASD_v0.13	2025-08-14 18:18:43

5	08141013_005	男	6	1	2025-08-07	25% 概率患有 ASD	DEVICE_ASD_001	姓名: Liu Yang; 操作：模型更新 ASD_v0.13	2025-08-14 18:18:43

6	08141013_006	男	14	1	2025-07-20	13% 概率患有 ASD	DEVICE_ASD_001	姓名: Chen Hong; 操作：模型更新 ASD_v0.13	2025-08-14 18:18:43

7	08141013_007	男	20	1	2025-07-03	25% 概率患有 ASD	DEVICE_ASD_001	姓名: Zhou Bin; 操作：模型更新 ASD_v0.13	2025-08-14 18:18:43

8	08141013_008	男	12	1	2025-07-28	21% 概率患有 ASD	DEVICE_ASD_001	姓名: Zhou Yang; 操作：模型更新 ASD_v0.13	2025-08-14 18:18:43

9	08141013_009	男	16	1	2025-07-28	10% 概率患有 ASD	DEVICE_ASD_001	姓名: Wu Tao; 操作：模型更新 ASD_v0.13	2025-08-14 18:18:43

10	08141013_010	男	22	1	2025-07-26	80% 概率患有 ASD	DEVICE_ASD_001	姓名: Chen Wei; 操作：模型更新 ASD_v0.13	2025-08-14 18:18:43

11	08141013_011	男	10	1	2025-07-07	22% 概率患有 ASD	DEVICE_ASD_001	姓名: Wang Jie; 操作：模型更新 ASD_v0.13	2025-08-14 18:18:43

12	08141013_012	男	8	1	2025-08-11	55% 概率患有 ASD	DEVICE_ASD_001	姓名: Zhang Ming; 操作：模型更新 ASD_v0.13	2025-08-14 18:18:43

13	08141013_013	男	11	1	2025-07-06	48% 概率患有 ASD	DEVICE_ASD_001	姓名: Wu Lei; 操作：模型更新 ASD_v0.13	2025-08-14 18:18:43

14	08141013_014	男	16	1	2025-07-28	72% 概率患有 ASD	DEVICE_ASD_001	姓名: Wu Chao; 操作：模型更新 ASD_v0.13	2025-08-14 18:18:43

15	08141013_015	男	10	1	2025-07-12	30% 概率患有 ASD	DEVICE_ASD_001	姓名: Zhou Jie; 操作：模型更新 ASD_v0.13	2025-08-14 18:18:43

16	08141013_016	男	8	1	2025-07-20	69% 概率患有 ASD	DEVICE_ASD_001	姓名: Liu Jie; 操作：模型更新 ASD_v0.13	2025-08-14 18:18:43

17	08141013_017	男	24	1	2025-07-16	39% 概率患有 ASD	DEVICE_ASD_001	姓名: Zhang Bin; 操作：模型更新 ASD_v0.13	2025-08-14 18:18:43

18	08141013_018	男	19	1	2025-08-12	41% 概率患有 ASD	DEVICE_ASD_001	姓名: Zhou Tao; 操作：模型更新 ASD_v0.13	2025-08-14 18:18:43

19	08141013_019	男	21	1	2025-08-08	45% 概率患有 ASD	DEVICE_ASD_001	姓名: Yang Bin; 操作：模型更新 ASD_v0.13	2025-08-14 18:18:43

20	08141013_020	男	7	1	2025-08-10	12% 概率患有 ASD	DEVICE_ASD_001	姓名: Zhou Chao; 操作：模型更新 ASD_v0.13	2025-08-14 18:18:43

21	08141013_021	男	21	2	2025-08-14	11% 概率患有 ASD	DEVICE_ASD_002	姓名: Zhang Ming; 操作：模型更新 ASD_v0.13	2025-08-14 18:18:43

22	08141013_022	男	9	2	2025-08-14	5% 概率患有 ASD	DEVICE_ASD_002	姓名: Wu Hong; 操作：模型更新 ASD_v0.13	2025-08-14 18:18:43
23  08151013_023    女  9   2   2025-08-15  85%概率患有ASD      DEVICE_ASD_001  姓名：Zhao  Yuanjian 操作更新： ASD_v0.14   2025-8-15   14:0:12。其中，如果患病概率大于80则认为是阳性，患病概率为40-80则是疑似案例。根据上面内容请基于提供的自闭症检测知识库回答：{user_message}"""}
            ],
            retrieval={
                "enable": True,
                "knowledge_id": knowledge_id  # 知识库ID
            },
            timeout=60  # 超时时间（秒）
        )

        # 5. 处理API响应
        print(f"RAG接口响应状态: {response.status_code}")
        print(f"响应内容: {response}")

        if response.status_code == 200:
            # 提取回答内容
            answer = response.output.get('text', '')
            if answer:
                return jsonify({'answer': answer})
            else:
                return jsonify({'error': 'API返回为空，未获取到答案'}), 500
        else:
            # 处理API错误
            error_msg = f"阿里云API调用失败: {response.message}"
            if hasattr(response, 'code'):
                error_msg += f" (错误码: {response.code})"
            return jsonify({'error': error_msg}), 500

    except Exception as e:
        # 捕获所有其他异常
        error_detail = f"服务器处理错误: {str(e)}"
        print(error_detail)  # 打印详细错误日志
        return jsonify({'error': error_detail}), 500
    