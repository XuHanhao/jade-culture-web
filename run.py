import os
import sys
from app import create_app, db
from app.models.user import User
from app.models.article import Article
from app.models.jade import Jade
from app.models.collection import Collection
from app.models.question import Question
from app.models.answer_record import AnswerRecord
from app.models.identify_question import IdentifyQuestion

# 创建应用实例
app = create_app(os.getenv("FLASK_ENV", "default"))


def init_db():
    """
    初始化数据库：删除原有表→创建新表→填充初始玉文化相关数据
    生产环境禁止执行 drop_all()，仅用于开发/首次部署初始化
    """
    with app.app_context():  # 激活Flask应用上下文（数据库操作必须依赖）
        # 仅在开发环境/显式指定初始化时执行删除表操作
        if app.config["ENV"] == "development" or os.getenv("INIT_DB", "false").lower() == "true":
            db.drop_all()
            print("⚠️  已删除现有数据库表（仅开发环境执行）")

        # 创建所有模型对应的数据库表
        db.create_all()
        print("✅ 数据库表结构创建成功")

        # ========== 1. 创建初始用户 ==========
        admin = User(
            username='admin',
            email='admin@example.com',
            role='admin'
        )
        admin.set_password('admin123')  # 调用User模型的密码加密方法
        db.session.add(admin)

        test_user = User(
            username='testuser',
            email='user@example.com',
            bio='A jade enthusiast with deep love for Chinese jade culture'
        )
        test_user.set_password('user123')
        db.session.add(test_user)

        # ========== 2. 玉石基础专区 - 文章 ==========
        article_jade_class = Article(
            title='软玉与硬玉核心区别：和田玉vs翡翠',
            category='jade_basics',
            content='''
### 一、核心定义
- 软玉（Nephrite）：摩氏硬度6.0-6.5，主要成分为透闪石，代表：和田玉、青海玉、俄罗斯玉
- 硬玉（Jadeite）：摩氏硬度6.5-7.0，主要成分为钠铝硅酸盐，代表：缅甸翡翠

### 二、品种细分
#### 软玉品类
1. 和田玉：新疆和田产，分白玉（羊脂白为顶级）、青玉、碧玉、墨玉、黄玉
2. 青海玉：青海格尔木产，透明度高，常带水线
3. 俄罗斯玉：俄贝加尔湖产，白度高但温润感稍逊

#### 硬玉（翡翠）品类
1. 老坑种：结构致密，水头足
2. 新坑种：质地疏松，透明度差
3. 铁龙生：满绿但水头差，多做薄雕
            ''',
            cover_url='/static/images/jade_basics/classify_cover.jpg'
        )

        article_jade_origin = Article(
            title='全球玉石核心产地：品质、产量与市场价值',
            category='jade_basics',
            content='''
### 一、硬玉（翡翠）核心产地
1. 缅甸（主产区）：
   - 帕敢矿区：老坑翡翠核心产区，高冰种/玻璃种集中，产量逐年递减
   - 会卡矿区：色料为主，易出满绿，但裂多
   - 市场认可度：95%以上的优质翡翠来自缅甸

2. 危地马拉：
   - 特点：颜色偏蓝绿，内部棉絮多，性价比高
   - 市场认可度：中低端市场，价格仅为缅甸翡翠1/5-1/10

3. 日本/美国：
   - 产量极少，无商业价值

### 二、软玉核心产地
1. 中国新疆（和田）：
   - 籽料：河床天然磨圆，温润度顶级，市价最高
   - 山料：矿山开采，产量大，价格亲民

2. 俄罗斯：
   - 白玉白度超和田，但油脂感不足，近年市场占比提升

3. 韩国春川：
   - 质地粗糙，颜色偏灰，多用于低端饰品
            ''',
            cover_url='/static/images/jade_basics/origin_cover.jpg'
        )

        article_jade_terms = Article(
            title='玉石专业术语通俗解读：从水头到色级',
            category='jade_basics',
            content='''
### 一、透明度术语（翡翠核心）
1. 玻璃种：透明度如玻璃，内部无棉絮，顶级品质
2. 冰种：透明度如冰块，有少量棉絮，高端品质
3. 糯种：透明度如糯米汤，棉絮多，中端主流
4. 豆种：几乎不透明，颗粒感强，入门级

### 二、颜色分级
#### 翡翠颜色
1. 帝王绿：浓艳均匀的正绿色，翡翠中的顶级色
2. 阳绿：鲜艳明亮的绿色，市场最受欢迎
3. 紫罗兰：紫调为主，分粉紫、茄紫、蓝紫
4. 黄翡：天然黄色，以鸡油黄为上品

#### 和田玉颜色
1. 羊脂白：白中带温润油脂感，非纯白，和田玉顶级
2. 菠菜绿：碧玉的顶级色，如菠菜叶般浓绿
3. 墨玉：黑如墨，透光见绿为上品

### 三、其他关键术语
1. 水头：翡翠的透明度，水头足=透明度高
2. 棉：内部白色絮状杂质，越少品质越高
3. 裂：天然裂纹，严重影响价值
            ''',
            cover_url='/static/images/jade_basics/terms_cover.jpg'
        )

        article_culture_dynasty = Article(
            title='中国玉石文化朝代时间线：从良渚到清代',
            category='culture_history',
            content='''
### 一、新石器时代（良渚/红山文化）
- 核心用途：祭祀礼器
- 典型器型：玉琮、玉璧、玉龙（红山C形龙）
- 工艺特征：简单打磨，无精细雕刻

### 二、商代
- 核心用途：权力象征，王室专属
- 典型器型：玉璋、玉戈、玉鸮
- 工艺特征：双面线刻，纹饰简洁

### 三、汉代
- 核心用途：葬玉（防腐）+ 礼玉
- 典型器型：金缕玉衣、玉蝉（含蝉）、玉握猪
- 工艺特征：游丝毛雕，线条细腻

### 四、唐代
- 核心用途：装饰玉（贵族佩戴）
- 典型器型：玉带板、玉飞天
- 工艺特征：受西域文化影响，造型丰满

### 五、宋代
- 核心用途：文人士大夫赏玩
- 典型器型：玉牌、玉砚、玉摆件
- 工艺特征：雅致写意，贴近自然

### 六、清代（乾隆时期巅峰）
- 核心用途：宫廷御用 + 收藏
- 典型器型：翡翠白菜、大禹治水玉山子
- 工艺特征：精工细作，镂空雕/俏色雕成熟
            ''',
            cover_url='/static/images/culture_history/dynasty_cover.jpg'
        )

        article_culture_craft = Article(
            title='中国三大玉雕流派：扬州、苏州、南阳',
            category='culture_history',
            content='''
### 一、扬州玉雕
- 核心特色：大件精品，精细镂空
- 代表工艺：山子雕（大型玉山）
- 代表作品：《大禹治水玉山》（故宫馆藏）
- 用料：多为和田玉大料，气势恢宏

### 二、苏州玉雕
- 核心特色：雅致写意，小件精品
- 代表工艺：薄胎雕、巧色雕
- 代表作品：玉牌、玉坠、文玩小件
- 风格：江南婉约，细节精致

### 三、南阳玉雕（镇平玉雕）
- 核心特色：浑厚大气，题材亲民
- 代表工艺：独山玉俏色雕
- 代表作品：大型摆件、人物造像
- 用料：独山玉为主，产量大，性价比高

### 四、其他流派
1. 北京玉雕：宫廷风格，用料考究
2. 广东玉雕：翡翠为主，注重抛光
            ''',
            cover_url='/static/images/culture_history/craft_cover.jpg'
        )

        article_culture_story = Article(
            title='中国十大名玉典故：和氏璧到翡翠白菜',
            category='culture_history',
            content='''
### 一、和氏璧
- 典故：楚人卞和献玉，历经三代楚王验证，最终成传国玉玺
- 文化意义：象征正统皇权，"完璧归赵"典故来源

### 二、金缕玉衣
- 背景：汉代王侯级葬玉，用金丝串联玉片制成
- 考古发现：河北满城汉墓（中山靖王刘胜）出土最完整
- 寓意：汉代认为玉能防腐，保尸身不腐

### 三、翡翠白菜（台北故宫）
- 材质：冰种翡翠，巧色雕
- 特色：白菜叶片翠绿，根部白玉，旁雕螽斯虫
- 寓意：百财聚来 + 多子多福

### 四、渎山大玉海
- 材质：墨玉
- 用途：元代宫廷酒器，重达3500公斤
- 现藏：北京北海公园团城

### 五、九龙璧
- 材质：和田白玉
- 特色：雕九条龙，清代宫廷至宝
            ''',
            cover_url='/static/images/culture_history/story_cover.jpg'
        )

        article_appreciation_standard = Article(
            title='玉石鉴赏四大核心：色、质、工、韵',
            category='appreciation',
            content='''
### 一、色：颜色要匀、正、浓、阳
1. 匀：颜色分布均匀，无杂色
2. 正：颜色纯正，无偏色（如翡翠绿不偏蓝/黄）
3. 浓：颜色饱和度高，不浅淡
4. 阳：颜色明亮，不暗沉

#### 正反案例
- 优质：帝王绿翡翠（匀+正+浓+阳）
- 普通：偏蓝的绿翡翠，颜色暗沉

### 二、质：质地要细、润、密
1. 细：颗粒细腻，无明显晶粒
2. 润：油脂感/温润感强（和田玉核心）
3. 密：结构致密，无疏松

#### 正反案例
- 优质：羊脂白玉（细腻如油脂）
- 普通：粗颗粒豆种翡翠

### 三、工：工艺要精、巧、合
1. 精：雕刻精细，无毛刺/瑕疵
2. 巧：巧用俏色（如翡翠的红皮雕成红叶）
3. 合：题材与造型匹配，比例协调

### 四、韵：韵味要雅、神、境
1. 雅：意境高雅，无俗套
2. 神：造型有神韵，栩栩如生
3. 境：有文化意境，如山水雕有诗画感
            ''',
            cover_url='/static/images/appreciation/standard_cover.jpg'
        )

        article_appreciation_anti_fake = Article(
            title='玉石鉴别避坑指南：6种常见仿品一眼识别',
            category='appreciation',
            content='''
### 一、玻璃仿玉
- 核心特征：内部有气泡，硬度低（可被钢针划动）
- 鉴别技巧：
  1. 强光下看内部，玻璃有圆形气泡，玉石无
  2. 钢针轻划，玻璃会留痕，玉石（翡翠/和田）不会

### 二、树脂仿玉
- 核心特征：重量轻，手感发飘，易老化发黄
- 鉴别技巧：
  1. 掂重量：同体积树脂仅为玉石1/3重量
  2. 闻气味：加热后有塑料味

### 三、染色玉（B/C货翡翠）
- 核心特征：颜色浮于表面，裂纹处有染料堆积
- 鉴别技巧：
  1. 放大镜看裂纹：染色玉裂纹有明显色素
  2. 紫光灯照射：染色部分会发荧光

### 四、水磨玉（低端料优化）
- 核心特征：表面被酸洗，结构疏松
- 鉴别技巧：
  1. 摸手感：水磨玉干涩，无天然温润感
  2. 滴水测试：水滴在表面会散开，天然玉会聚拢

### 五、拼接玉
- 核心特征：有拼接缝，放大镜可见胶水痕迹
- 鉴别技巧：强光侧照，拼接处有明显分界线

### 六、料器仿玉
- 核心特征：质地均匀，无天然纹理
- 鉴别技巧：看纹理，天然玉有棉絮/纹路，料器完全均匀
            ''',
            cover_url='/static/images/appreciation/anti_fake_cover.jpg'
        )

        article_appreciation_topic = Article(
            title='玉石鉴赏专题合集：从入门到收藏',
            category='appreciation',
            content='''
### 专题1：古代礼玉鉴赏
- 核心品类：玉琮、玉璧、玉璋、玉圭
- 鉴赏要点：
  1. 看工艺：古玉的包浆、沁色（天然沁vs人工做旧）
  2. 看器型：符合对应朝代的形制特征

### 专题2：现代收藏玉
- 核心品类：和田玉籽料、玻璃种翡翠、碧玉摆件
- 收藏要点：
  1. 看证书：权威机构鉴定证书（NGTC/GIC）
  2. 看稀缺性：籽料的皮色、翡翠的种水色

### 专题3：玉石养生
- 科学依据：玉石含微量元素（钙、镁、铁），长期佩戴可接触皮肤吸收
- 养生品类：和田玉（软玉）比翡翠更适合贴身佩戴
- 注意：养生仅为辅助，不可替代医疗

### 专题4：新手避坑清单
1. 不买"捡漏"的天价玉（无漏可捡）
2. 不买无证书的高端玉
3. 不买染色/拼接的优化玉
            ''',
            cover_url='/static/images/appreciation/topic_cover.jpg'
        )

        # ========== 玉石数据 ==========
        jade_hetian_sheep = Jade(
            name='和田羊脂白玉（籽料）',
            type='Nephrite',
            origin='Xinjiang Hotan (Seed material)',
            era='Modern',
            description='白中带温润油脂感，无明显棉絮，摩氏硬度6.2，籽料天然皮色，和田玉顶级品类',
            image_url='/static/images/jade_basics/hetian_sheep_white.jpg',
            tags='nephrite,xinjiang,seed,sheep fat white,top grade'
        )

        jade_qinghai_white = Jade(
            name='青海白玉',
            type='Nephrite',
            origin='Qinghai Golmud',
            era='Modern',
            description='透明度高于和田玉，常带水线，白度高但油脂感稍逊，性价比高',
            image_url='/static/images/jade_basics/qinghai_white.jpg',
            tags='nephrite,qinghai,white,water line,affordable'
        )

        jade_russian_jasper = Jade(
            name='俄罗斯碧玉',
            type='Nephrite',
            origin='Russia Baikal',
            era='Modern',
            description='菠菜绿为主，颜色浓艳，内部棉絮少，近年市场主流碧玉品种',
            image_url='/static/images/jade_basics/russian_jasper.jpg',
            tags='nephrite,russia,jasper,spinach green,mainstream'
        )

        jade_hetian_black = Jade(
            name='和田墨玉',
            type='Nephrite',
            origin='Xinjiang Hotan',
            era='Modern',
            description='黑如墨，透光可见绿色基底，无裂纹为上品，多用于雕刻摆件',
            image_url='/static/images/jade_basics/hetian_black.jpg',
            tags='nephrite,xinjiang,black jade,transparent green,ornament'
        )

        jade_feicui_glass = Jade(
            name='玻璃种翡翠（帝王绿）',
            type='Jadeite',
            origin='Myanmar Pagan',
            era='Modern',
            description='透明度如玻璃，帝王绿底色，无棉絮无裂纹，翡翠顶级品类，市价千万级',
            image_url='/static/images/jade_basics/feicui_glass_emperor.jpg',
            tags='jadeite,myanmar,glass type,emperor green,top grade'
        )

        jade_feicui_ice = Jade(
            name='冰种翡翠（阳绿）',
            type='Jadeite',
            origin='Myanmar Hpakant',
            era='Modern',
            description='透明度如冰块，阳绿色分布均匀，少量棉絮，高端翡翠主流品类',
            image_url='/static/images/jade_basics/feicui_ice_green.jpg',
            tags='jadeite,myanmar,ice type,positive green,high end'
        )

        jade_feicui_waxy = Jade(
            name='糯种翡翠（紫罗兰）',
            type='Jadeite',
            origin='Myanmar K会卡',
            era='Modern',
            description='透明度如糯米汤，紫调为主，茄紫色系，中端翡翠代表',
            image_url='/static/images/jade_basics/feicui_waxy_violet.jpg',
            tags='jadeite,myanmar,waxy type,violet,mid end'
        )

        jade_feicui_guatemala = Jade(
            name='危地马拉翡翠',
            type='Jadeite',
            origin='Guatemala',
            era='Modern',
            description='蓝绿色调，内部棉絮多，价格仅为缅甸翡翠1/8，中低端市场主流',
            image_url='/static/images/jade_basics/feicui_guatemala.jpg',
            tags='jadeite,guatemala,blue green,cheap,mid-low end'
        )

        jade_heshi_bi = Jade(
            name='和氏璧（复刻品）',
            type='Nephrite',
            origin='Xinjiang Hotan (Replica)',
            era='Warring States (Replica)',
            description='复刻战国和氏璧形制，扁圆形玉璧，青绿色和田玉，象征正统皇权',
            image_url='/static/images/culture_history/heshi_bi.jpg',
            tags='nephrite,warring states,replica,hexibi,royal symbol'
        )

        jade_jinlv_yuyi = Jade(
            name='金缕玉衣（复刻品）',
            type='Nephrite',
            origin='Henan Nanyang (Replica)',
            era='Han Dynasty (Replica)',
            description='复刻汉代金缕玉衣，和田白玉片串联金丝，汉代葬玉代表',
            image_url='/static/images/culture_history/jinlv_yuyi.jpg',
            tags='nephrite,han dynasty,replica,gold thread jade coat,burial jade'
        )

        jade_feicui_cabbage = Jade(
            name='翡翠白菜（复刻品）',
            type='Jadeite',
            origin='Myanmar (Replica)',
            era='Qing Dynasty (Replica)',
            description='复刻台北故宫翡翠白菜，冰种翡翠巧色雕，白菜+螽斯虫造型',
            image_url='/static/images/culture_history/feicui_cabbage.jpg',
            tags='jadeite,qing dynasty,replica,jade cabbage,carving'
        )

        # ========== 答题数据 ==========
        q1 = Question(
            content='以下哪种翡翠属于顶级品类？',
            option_a='糯种紫罗兰',
            option_b='玻璃种帝王绿',
            option_c='危地马拉蓝绿翡翠',
            option_d='豆种阳绿',
            correct_answer='B',
            difficulty='basic',
            category='jade_basics',
            analysis='玻璃种帝王绿翡翠透明度如玻璃，颜色浓艳均匀，是翡翠中的顶级品类'
        )

        q2 = Question(
            content='和田玉的摩氏硬度约为？',
            option_a='5.0-5.5',
            option_b='6.0-6.5',
            option_c='7.0-7.5',
            option_d='8.0-8.5',
            correct_answer='B',
            difficulty='basic',
            category='jade_basics',
            analysis='和田玉（软玉）的摩氏硬度为6.0-6.5，翡翠（硬玉）为6.5-7.0'
        )

        q3 = Question(
            content='羊脂白玉的核心特征是？',
            option_a='纯白无杂色',
            option_b='白中带油脂温润感',
            option_c='透明度极高',
            option_d='硬度高于翡翠',
            correct_answer='B',
            difficulty='advanced',
            category='jade_basics',
            analysis='羊脂白玉并非纯白，而是白中带温润的油脂感，这是其区别于普通白玉的核心特征'
        )

        q4 = Question(
            content='汉代葬玉中最具代表性的是？',
            option_a='玉琮',
            option_b='金缕玉衣',
            option_c='玉璋',
            option_d='翡翠白菜',
            correct_answer='B',
            difficulty='basic',
            category='culture_history',
            analysis='金缕玉衣是汉代王侯级别的葬玉，用金丝串联玉片制成，象征身份地位'
        )

        q5 = Question(
            content='扬州玉雕的核心特色是？',
            option_a='小件精品，雅致写意',
            option_b='大件山子雕，精细镂空',
            option_c='独山玉俏色雕',
            option_d='翡翠薄胎雕',
            correct_answer='B',
            difficulty='advanced',
            category='culture_history',
            analysis='扬州玉雕以大件山子雕为代表，擅长精细镂空，《大禹治水玉山》是其经典作品'
        )

        q6 = Question(
            content='鉴别玻璃仿玉的核心技巧是？',
            option_a='看内部气泡',
            option_b='掂重量',
            option_c='看颜色分布',
            option_d='摸温润感',
            correct_answer='A',
            difficulty='basic',
            category='appreciation',
            analysis='玻璃仿玉内部会有圆形气泡，而天然玉石无气泡，这是最直观的鉴别特征'
        )

        q7 = Question(
            content='玉石鉴赏"色、质、工、韵"中，"韵"指的是？',
            option_a='颜色均匀',
            option_b='质地细腻',
            option_c='工艺精细',
            option_d='意境高雅',
            correct_answer='D',
            difficulty='advanced',
            category='appreciation',
            analysis='"韵"是玉石的文化意境，要求造型有神韵、意境高雅，是鉴赏的最高维度'
        )

        # ========== 鉴别题数据 ==========
        iq1 = IdentifyQuestion(
            image_url='/static/images/appreciation/real_hetian_seed.jpg',
            is_real=True,
            reason='该和田玉籽料有天然皮色，内部无气泡，手感温润，钢针划动无痕迹，符合天然软玉特征',
            knowledge_link=f'/articles/{article_appreciation_anti_fake.id}'
        )

        iq2 = IdentifyQuestion(
            image_url='/static/images/appreciation/real_feicui_ice.jpg',
            is_real=True,
            reason='该冰种翡翠颜色浮于内部，裂纹处无染料堆积，紫光灯照射无荧光，符合天然翡翠特征',
            knowledge_link=f'/articles/{article_appreciation_anti_fake.id}'
        )

        iq3 = IdentifyQuestion(
            image_url='/static/images/appreciation/fake_glass.jpg',
            is_real=False,
            reason='内部可见圆形气泡，钢针轻划有明显划痕，重量轻于同体积天然玉，为玻璃仿玉',
            knowledge_link=f'/articles/{article_appreciation_anti_fake.id}'
        )

        iq4 = IdentifyQuestion(
            image_url='/static/images/appreciation/fake_dyed.jpg',
            is_real=False,
            reason='颜色浮于表面，裂纹处有明显染料堆积，紫光灯照射发荧光，为染色B货翡翠',
            knowledge_link=f'/articles/{article_appreciation_anti_fake.id}'
        )

        # 批量添加数据到数据库会话
        article_list = [
            article_jade_class, article_jade_origin, article_jade_terms,
            article_culture_dynasty, article_culture_craft, article_culture_story,
            article_appreciation_standard, article_appreciation_anti_fake, article_appreciation_topic
        ]
        for art in article_list:
            db.session.add(art)

        jade_list = [
            jade_hetian_sheep, jade_qinghai_white, jade_russian_jasper, jade_hetian_black,
            jade_feicui_glass, jade_feicui_ice, jade_feicui_waxy, jade_feicui_guatemala,
            jade_heshi_bi, jade_jinlv_yuyi, jade_feicui_cabbage
        ]
        for jd in jade_list:
            db.session.add(jd)

        question_list = [q1, q2, q3, q4, q5, q6, q7]
        for q in question_list:
            db.session.add(q)

        identify_list = [iq1, iq2, iq3, iq4]
        for iq in identify_list:
            db.session.add(iq)

        # 提交所有数据到数据库
        db.session.commit()
        print("✅ 初始数据填充完成：")
        print("  - 9篇玉文化专题文章（基础/历史/鉴赏）")
        print("  - 11种玉石样本（和田玉/翡翠/古玉复刻）")
        print("  - 7道知识答题（基础/进阶难度）")
        print("  - 4道玉石鉴别题（真品/仿品对比）")
        print("\n🔑 初始账号：")
        print("  管理员：admin@example.com / admin123")
        print("  测试用户：user@example.com / user123")


# 支持命令行触发数据库初始化（例如：python render.py init-db）
if len(sys.argv) > 1 and sys.argv[1] == "init-db":
    with app.app_context():
        init_db()
    sys.exit(0)

if __name__ == "__main__":
    print("开始运行")
    # 启动Flask应用
    app.run(
        host=os.getenv("HOST", "0.0.0.0"),  # 监听所有网络地址（适配render部署）
        port=int(os.getenv("PORT", 5000)),  # 端口优先读取环境变量（render自动分配）
        debug=app.config["DEBUG"]  # Debug模式由应用配置决定
    )