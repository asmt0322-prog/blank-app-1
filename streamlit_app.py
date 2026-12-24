import streamlit as st
import pandas as pd


st.set_page_config(
    page_title="سِند | منصة الصيانة والمقاولات",
    page_icon="🛠️",
    layout="wide",
    initial_sidebar_state="expanded",
)

st.markdown(
    """
    <style>
    html, body, [class*="css"], [data-testid="stAppViewContainer"] {
        font-family: 'IBM Plex Sans Arabic', Tahoma, Arial, sans-serif;
        direction: rtl;
    }
    [data-testid="stSidebar"] { direction: rtl; text-align: right; }
    [data-testid="stMarkdownContainer"] { text-align: right; }
    .stApp { background: #f5f7fa; }
    .block-container { padding-top: 1.4rem; padding-bottom: 3rem; max-width: 1440px; }
    .hero {
        background: linear-gradient(115deg, #102c3c 0%, #174e59 58%, #248075 100%);
        border-radius: 22px; padding: 2rem 2.2rem; color: white; margin-bottom: 1.3rem;
        box-shadow: 0 14px 35px rgba(16, 44, 60, .13);
    }
    .hero h1 { font-size: 2rem; margin: .15rem 0 .4rem; color: white; }
    .hero p { color: #d3e8e5; margin: 0; font-size: 1rem; }
    .eyebrow { color: #8dd4bd; font-weight: 600; font-size: .88rem; }
    .panel {
        background: white; border: 1px solid #e8edf0; border-radius: 16px;
        padding: 1.15rem 1.25rem; margin: .45rem 0 1rem;
        box-shadow: 0 5px 16px rgba(21, 49, 63, .035);
    }
    .panel h3 { margin: 0 0 .4rem; color: #173847; font-size: 1.05rem; }
    .muted { color: #6b7b84; font-size: .9rem; }
    .pill {
        display: inline-block; padding: .2rem .65rem; border-radius: 99px;
        background: #e7f4ef; color: #1d725f; font-size: .8rem; font-weight: 600;
    }
    div[data-testid="stMetric"] {
        background: white; padding: 1rem 1.1rem; border: 1px solid #e8edf0;
        border-radius: 15px; box-shadow: 0 5px 16px rgba(21, 49, 63, .035);
    }
    div[data-testid="stMetricLabel"] { color: #687983; }
    .stButton > button, .stFormSubmitButton > button {
        border-radius: 10px; font-weight: 600; min-height: 2.65rem;
    }
    [data-testid="stDataFrame"] { direction: rtl; }
    </style>
    """,
    unsafe_allow_html=True,
)


def seed_data():
    if "requests" not in st.session_state:
        st.session_state.requests = [
            {
                "id": "SD-2408",
                "client": "نورة العتيبي",
                "category": "صيانة منزلية",
                "description": "تسرب مياه أسفل حوض المطبخ",
                "status": "متاح",
                "location": "الرياض، حي النرجس",
                "lat": 24.817,
                "lon": 46.663,
                "technician": "",
                "warranty": True,
            },
            {
                "id": "SD-2407",
                "client": "خالد السالم",
                "category": "صيانة سيارات",
                "description": "فحص البطارية وتشغيل السيارة",
                "status": "قيد التنفيذ",
                "location": "الرياض، حي الياسمين",
                "lat": 24.835,
                "lon": 46.646,
                "technician": "فهد الحربي",
                "warranty": True,
            },
            {
                "id": "SD-2406",
                "client": "شركة أفق",
                "category": "مقاولات مباني",
                "description": "معاينة تشققات في الجدار الخارجي",
                "status": "مكتمل",
                "location": "الرياض، حي الملقا",
                "lat": 24.790,
                "lon": 46.605,
                "technician": "سعد القحطاني",
                "warranty": True,
            },
        ]
    if "inventory" not in st.session_state:
        st.session_state.inventory = [
            {"name": "خلاط مياه كروم", "category": "سباكة", "price": 89.0, "quantity": 14, "store": "متجر البيت"},
            {"name": "بطارية سيارة 70 أمبير", "category": "سيارات", "price": 420.0, "quantity": 6, "store": "قطع الغيار الحديثة"},
            {"name": "دهان داخلي أبيض 18 لتر", "category": "مواد بناء", "price": 135.0, "quantity": 22, "store": "متجر البيت"},
        ]
    if "store_orders" not in st.session_state:
        st.session_state.store_orders = [
            {"id": "PO-1032", "item": "خلاط مياه كروم × 1", "buyer": "فهد الحربي", "status": "طلب جديد"},
            {"id": "PO-1031", "item": "بطارية سيارة 70 أمبير × 1", "buyer": "عميل مباشر", "status": "قيد التجهيز"},
        ]
    if "users" not in st.session_state:
        st.session_state.users = [
            {"name": "نورة العتيبي", "role": "عميلة", "phone": "05•• ••• 2481", "active": True},
            {"name": "فهد الحربي", "role": "فني", "phone": "05•• ••• 6310", "active": True},
            {"name": "متجر البيت", "role": "متجر", "phone": "05•• ••• 9072", "active": True},
            {"name": "سعد القحطاني", "role": "مقاول", "phone": "05•• ••• 1184", "active": True},
        ]


seed_data()

ROLES = {
    "العميل": ["الرئيسية", "طلب خدمة", "طلباتي", "سوق المواد"],
    "الفني / المقاول": ["الرئيسية", "الطلبات المتاحة", "أعمالي", "سوق المواد"],
    "محل التجزئة": ["الرئيسية", "المخزون", "طلبات الشراء"],
    "مدير النظام": ["الرئيسية", "إدارة المستخدمين", "مراقبة الطلبات"],
}

with st.sidebar:
    st.markdown("## 🛠️ سِند")
    st.caption("منصة الصيانة والمقاولات")
    role = st.selectbox("الدخول بصفة", list(ROLES))
    page_key = f"navigation_{role}"
    if st.session_state.pop("client_page", False) and role == "العميل":
        st.session_state[page_key] = "طلب خدمة"
    page = st.radio("القائمة", ROLES[role], key=page_key, label_visibility="collapsed")
    st.divider()
    st.markdown('<span class="pill">بيئة تجريبية</span>', unsafe_allow_html=True)
    st.caption("البيانات الحالية محفوظة في الجلسة فقط.")

headings = {
    "العميل": ("أهلاً بك في سِند", "كل خدمة تحتاجها، من فني موثوق إلى باب منزلك."),
    "الفني / المقاول": ("مساحة عملك", "اكتشف الطلبات القريبة، ونظّم أعمالك واحتياجاتك."),
    "محل التجزئة": ("إدارة متجرك", "تابع المخزون وطلبات الشراء من مكان واحد."),
    "مدير النظام": ("مركز العمليات", "صورة مباشرة عن نشاط المنصة ومؤشرات التشغيل."),
}
title, subtitle = headings[role]
st.markdown(
    f'<div class="hero"><div class="eyebrow">منصة سِند للخدمات المتكاملة</div>'
    f'<h1>{title}</h1><p>{subtitle}</p></div>',
    unsafe_allow_html=True,
)


def show_request_card(request, show_actions=False, key_prefix="request"):
    with st.container():
        st.markdown(
            f'<div class="panel"><div style="display:flex;justify-content:space-between;gap:12px">'
            f'<h3>{request["category"]} <span class="muted">· {request["id"]}</span></h3>'
            f'<span class="pill">{request["status"]}</span></div>'
            f'<div>{request["description"]}</div>'
            f'<div class="muted" style="margin-top:8px">📍 {request["location"]} '
            f'{" · " + request["client"] if role != "العميل" else ""}</div></div>',
            unsafe_allow_html=True,
        )
        if show_actions:
            accept_col, reject_col, _ = st.columns([1, 1, 5])
            if accept_col.button("قبول الطلب", key=f"{key_prefix}-accept-{request['id']}"):
                request["status"] = "تم القبول"
                request["technician"] = "فهد الحربي"
                st.success(f"تم قبول الطلب {request['id']}")
                st.rerun()
            if reject_col.button("تجاهل", key=f"{key_prefix}-reject-{request['id']}"):
                request["status"] = "مرفوض"
                st.rerun()


if role == "العميل":
    if page == "الرئيسية":
        open_requests = sum(r["status"] not in ("مكتمل", "مرفوض") and r["client"] == "نورة العتيبي" for r in st.session_state.requests)
        c1, c2, c3 = st.columns(3)
        c1.metric("طلباتي النشطة", open_requests, "تحديث فوري")
        c2.metric("الخدمات المتاحة", "٣ فئات")
        c3.metric("تغطية المدينة", "الرياض")
        st.subheader("كيف نساعدك اليوم؟")
        service_cols = st.columns(3)
        for col, icon, name, desc in zip(
            service_cols,
            ["🚗", "🏠", "🏗️"],
            ["صيانة سيارات", "صيانة منزلية", "مقاولات مباني"],
            ["فحص وإصلاح المركبات", "سباكة وكهرباء وتكييف", "ترميم وأعمال إنشاء"],
        ):
            col.markdown(f'<div class="panel"><h3>{icon} {name}</h3><span class="muted">{desc}</span></div>', unsafe_allow_html=True)
        st.info("اطلب الخدمة، أضف موقعك، وتابع حالة العمل خطوة بخطوة.")
        if st.button("＋ إنشاء طلب خدمة", type="primary"):
            st.session_state.client_page = True
            st.rerun()
    elif page == "طلب خدمة":
        st.subheader("طلب خدمة جديدة")
        st.caption("أخبرنا بالتفاصيل، وسنساعدك في الوصول إلى مقدم الخدمة المناسب.")
        with st.form("new_request_form", clear_on_submit=True):
            category = st.selectbox("فئة الخدمة", ["صيانة سيارات", "صيانة منزلية", "مقاولات مباني"])
            description = st.text_area("وصف المشكلة", placeholder="اكتب وصفاً مختصراً يساعد الفني على فهم احتياجك...")
            location = st.text_input("الموقع", value="الرياض، حي النرجس", help="في النسخة المتصلة يمكن تحديد الموقع بدقة من الخريطة.")
            loc_col1, loc_col2 = st.columns(2)
            latitude = loc_col1.number_input("خط العرض", value=24.817, format="%.5f")
            longitude = loc_col2.number_input("خط الطول", value=46.663, format="%.5f")
            photo = st.file_uploader("صورة للمشكلة (اختياري)", type=["png", "jpg", "jpeg"])
            warranty = st.checkbox("أوافق على سياسة الضمان وشروط الخدمة")
            submit = st.form_submit_button("إرسال الطلب", type="primary", use_container_width=True)
            if submit:
                if not description.strip():
                    st.error("يرجى كتابة وصف للمشكلة.")
                elif not warranty:
                    st.error("يجب الموافقة على سياسة الضمان قبل إرسال الطلب.")
                else:
                    request_id = f"SD-{2409 + len(st.session_state.requests)}"
                    st.session_state.requests.insert(
                        0,
                        {
                            "id": request_id,
                            "client": "نورة العتيبي",
                            "category": category,
                            "description": description.strip(),
                            "status": "قيد الانتظار",
                            "location": location or "لم يحدد",
                            "lat": latitude,
                            "lon": longitude,
                            "technician": "",
                            "warranty": True,
                            "photo_name": photo.name if photo else "",
                        },
                    )
                    st.success(f"تم إرسال طلبك بنجاح. رقم الطلب: {request_id}")
                    st.rerun()
    elif page == "طلباتي":
        my_requests = [r for r in st.session_state.requests if r["client"] == "نورة العتيبي"]
        if my_requests:
            status_order = ["قيد الانتظار", "متاح", "تم القبول", "في الطريق", "قيد التنفيذ", "مكتمل"]
            for request in my_requests:
                show_request_card(request, key_prefix="client")
                current = request["status"]
                if current in status_order:
                    st.progress((status_order.index(current) + 1) / len(status_order), text=f"حالة الطلب: {current}")
                if request.get("technician"):
                    st.caption(f"مقدم الخدمة: {request['technician']}")
        else:
            st.info("لا توجد طلبات حتى الآن. ابدأ بطلب خدمة جديدة.")
    elif page == "سوق المواد":
        st.subheader("مواد وقطع غيار")
        st.caption("تصفح منتجات المتاجر المتاحة لاحتياجك.")
        products = st.session_state.inventory
        cols = st.columns(3)
        for i, product in enumerate(products):
            with cols[i % 3]:
                st.markdown(
                    f'<div class="panel"><h3>📦 {product["name"]}</h3>'
                    f'<div class="muted">{product["category"]} · {product["store"]}</div>'
                    f'<div style="margin-top:12px"><strong>{product["price"]:.2f} ر.س</strong>'
                    f' <span class="muted">· المتوفر {product["quantity"]}</span></div></div>',
                    unsafe_allow_html=True,
                )
                if st.button("طلب المنتج", key=f"buy-{i}"):
                    st.session_state.store_orders.insert(0, {
                        "id": f"PO-{1033 + len(st.session_state.store_orders)}",
                        "item": f'{product["name"]} × 1',
                        "buyer": "نورة العتيبي",
                        "status": "طلب جديد",
                    })
                    st.success("تم إرسال طلب الشراء إلى المتجر.")

elif role == "الفني / المقاول":
    if page == "الرئيسية":
        available = sum(r["status"] == "متاح" for r in st.session_state.requests)
        mine = sum(r["technician"] == "فهد الحربي" and r["status"] not in ("مكتمل", "مرفوض") for r in st.session_state.requests)
        c1, c2, c3 = st.columns(3)
        c1.metric("طلبات قريبة", available)
        c2.metric("أعمالي الحالية", mine)
        c3.metric("التقييم", "٤.٩ / ٥")
        st.subheader("فرص مناسبة لك")
        listed = [r for r in st.session_state.requests if r["status"] == "متاح"]
        if listed:
            for request in listed[:2]:
                show_request_card(request, True, "home")
        else:
            st.success("أنت على اطلاع. ستظهر الطلبات الجديدة هنا.")
    elif page == "الطلبات المتاحة":
        st.subheader("الطلبات المتاحة في منطقتك")
        st.caption("اختر الطلب المناسب لك، وسيتم تحديث حالته في لوحة العميل.")
        available = [r for r in st.session_state.requests if r["status"] == "متاح"]
        if available:
            for request in available:
                show_request_card(request, True, "market")
        else:
            st.info("لا توجد طلبات متاحة حالياً.")
    elif page == "أعمالي":
        st.subheader("أعمالي")
        mine = [r for r in st.session_state.requests if r["technician"] == "فهد الحربي"]
        for request in mine:
            show_request_card(request, key_prefix="work")
            cols = st.columns([1, 1, 1, 3])
            choices = ["تم القبول", "في الطريق", "قيد التنفيذ", "مكتمل"]
            selected = cols[0].selectbox("تحديث الحالة", choices, index=choices.index(request["status"]) if request["status"] in choices else 0, key=f"status-{request['id']}")
            if cols[1].button("حفظ الحالة", key=f"save-{request['id']}"):
                request["status"] = selected
                st.success("تم تحديث حالة العمل.")
                st.rerun()
            if cols[2].button("طلب مواد", key=f"materials-{request['id']}"):
                st.session_state.store_orders.insert(0, {
                    "id": f"PO-{1033 + len(st.session_state.store_orders)}",
                    "item": "طلب مواد لموقع العمل",
                    "buyer": "فهد الحربي",
                    "status": "طلب جديد",
                })
                st.success("تم إرسال طلب المواد إلى المتجر.")
        if not mine:
            st.info("لم تقبل أي طلبات بعد.")
    elif page == "سوق المواد":
        st.subheader("سوق المواد")
        cols = st.columns(3)
        for i, product in enumerate(st.session_state.inventory):
            with cols[i % 3]:
                st.markdown(
                    f'<div class="panel"><h3>📦 {product["name"]}</h3>'
                    f'<div class="muted">{product["category"]} · {product["store"]}</div>'
                    f'<strong>{product["price"]:.2f} ر.س</strong> · الكمية {product["quantity"]}</div>',
                    unsafe_allow_html=True,
                )
                if st.button("طلب للموقع", key=f"tech-buy-{i}"):
                    st.session_state.store_orders.insert(0, {
                        "id": f"PO-{1033 + len(st.session_state.store_orders)}",
                        "item": f'{product["name"]} × 1',
                        "buyer": "فهد الحربي",
                        "status": "طلب جديد",
                    })
                    st.success("تم إرسال الطلب إلى المتجر.")

elif role == "محل التجزئة":
    if page == "الرئيسية":
        orders_count = len([o for o in st.session_state.store_orders if o["status"] != "تم التسليم"])
        stock_count = sum(i["quantity"] for i in st.session_state.inventory)
        c1, c2, c3 = st.columns(3)
        c1.metric("طلبات تحتاج متابعة", orders_count)
        c2.metric("منتجات في المخزون", len(st.session_state.inventory))
        c3.metric("إجمالي الوحدات", stock_count)
        st.subheader("آخر طلبات الشراء")
        for order in st.session_state.store_orders[:3]:
            st.markdown(f'<div class="panel"><h3>{order["item"]}</h3><span class="muted">{order["id"]} · {order["buyer"]}</span>　<span class="pill">{order["status"]}</span></div>', unsafe_allow_html=True)
    elif page == "المخزون":
        st.subheader("إدارة المخزون")
        with st.form("add_inventory_form", clear_on_submit=True):
            st.markdown("#### إضافة منتج")
            name_col, cat_col = st.columns(2)
            product_name = name_col.text_input("اسم القطعة / المنتج")
            category = cat_col.selectbox("الفئة", ["سباكة", "كهرباء", "سيارات", "مواد بناء", "أخرى"])
            price_col, quantity_col = st.columns(2)
            price = price_col.number_input("السعر (ر.س)", min_value=0.0, step=1.0)
            quantity = quantity_col.number_input("الكمية", min_value=0, step=1)
            image = st.file_uploader("صورة المنتج (اختياري)", type=["png", "jpg", "jpeg"], key="inventory-image")
            add_product = st.form_submit_button("إضافة المنتج", type="primary")
            if add_product:
                if not product_name.strip():
                    st.error("أدخل اسم المنتج.")
                else:
                    st.session_state.inventory.append({
                        "name": product_name.strip(),
                        "category": category,
                        "price": price,
                        "quantity": quantity,
                        "store": "متجر البيت",
                        "image_name": image.name if image else "",
                    })
                    st.success("تمت إضافة المنتج.")
                    st.rerun()
        st.markdown("#### المنتجات الحالية")
        if st.session_state.inventory:
            inventory_df = pd.DataFrame(st.session_state.inventory)
            st.dataframe(inventory_df[["name", "category", "price", "quantity"]], hide_index=True, use_container_width=True)
            remove_name = st.selectbox("اختر منتجاً لحذفه", [item["name"] for item in st.session_state.inventory])
            if st.button("حذف المنتج المحدد"):
                st.session_state.inventory = [item for item in st.session_state.inventory if item["name"] != remove_name]
                st.success("تم حذف المنتج.")
                st.rerun()
        else:
            st.info("لا توجد منتجات في المخزون.")
    elif page == "طلبات الشراء":
        st.subheader("طلبات الشراء الواردة")
        for order in st.session_state.store_orders:
            st.markdown(f'<div class="panel"><h3>{order["item"]}</h3><div class="muted">{order["id"]} · مقدم الطلب: {order["buyer"]}</div><span class="pill">{order["status"]}</span></div>', unsafe_allow_html=True)
            if order["status"] != "تم التسليم":
                options = ["طلب جديد", "قيد التجهيز", "في الطريق", "تم التسليم"]
                selected = st.selectbox("تحديث الحالة", options, index=options.index(order["status"]) if order["status"] in options else 0, key=f"order-status-{order['id']}")
                if st.button("حفظ التحديث", key=f"order-save-{order['id']}"):
                    order["status"] = selected
                    st.success("تم تحديث حالة الطلب.")
                    st.rerun()

else:
    if page == "الرئيسية":
        requests = st.session_state.requests
        pending = sum(r["status"] in ("قيد الانتظار", "متاح") for r in requests)
        active_techs = sum(u["active"] and u["role"] in ("فني", "مقاول") for u in st.session_state.users)
        sales = sum(float(p["price"]) * int(p["quantity"]) for p in st.session_state.inventory)
        c1, c2, c3, c4 = st.columns(4)
        c1.metric("إجمالي الطلبات", len(requests))
        c2.metric("طلبات بانتظار التنفيذ", pending)
        c3.metric("الفنيون النشطون", active_techs)
        c4.metric("قيمة المخزون", f"{sales:,.0f} ر.س")
        st.subheader("مواقع الطلبات النشطة")
        active_locations = [r for r in requests if r["status"] not in ("مكتمل", "مرفوض")]
        if active_locations:
            st.map(pd.DataFrame([{"lat": r["lat"], "lon": r["lon"]} for r in active_locations]), use_container_width=True)
            st.caption("مواقع تقريبية للطلبات النشطة ضمن البيانات التجريبية.")
        st.subheader("آخر الطلبات")
        for request in requests[:5]:
            show_request_card(request, key_prefix="admin")
        st.caption("مؤشرات هذه النسخة مبنية على بيانات تجريبية، وليست معاملات مالية فعلية.")
    elif page == "إدارة المستخدمين":
        st.subheader("إدارة المستخدمين")
        st.caption("إيقاف الحساب يمنع ظهوره كحساب نشط في مؤشرات لوحة التحكم.")
        for index, user in enumerate(st.session_state.users):
            c1, c2, c3, c4 = st.columns([2, 1, 2, 1])
            c1.write(user["name"])
            c2.write(user["role"])
            c3.write(user["phone"])
            action = "إيقاف" if user["active"] else "تفعيل"
            if c4.button(action, key=f"user-toggle-{index}"):
                user["active"] = not user["active"]
                st.rerun()
            c1.caption("نشط" if user["active"] else "موقوف")
        st.divider()
        st.markdown("**العمولة والمدفوعات**")
        st.info("واجهة الدفع الإلكتروني والعمولات تحتاج ربط مزود دفع ومفاتيح تهيئة قبل تفعيل التحصيل.")
    elif page == "مراقبة الطلبات":
        st.subheader("مراقبة الطلبات")
        filter_status = st.selectbox("تصفية حسب الحالة", ["الكل"] + sorted(set(r["status"] for r in st.session_state.requests)))
        requests = st.session_state.requests
        if filter_status != "الكل":
            requests = [r for r in requests if r["status"] == filter_status]
        if requests:
            table = pd.DataFrame(
                [
                    {
                        "رقم الطلب": r["id"],
                        "العميل": r["client"],
                        "الفئة": r["category"],
                        "الحالة": r["status"],
                        "الموقع": r["location"],
                        "الفني": r["technician"] or "—",
                    }
                    for r in requests
                ]
            )
            st.dataframe(table, hide_index=True, use_container_width=True)
        else:
            st.info("لا توجد طلبات بهذه الحالة.")
