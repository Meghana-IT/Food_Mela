import streamlit as st
import requests as r

be_server_url = "http://127.0.0.1:8000"

st.title("Food Hall")

opt = st.sidebar.selectbox(
    "Choose below",
    ["Post", "Get", "Update", "Delete"]
)

# POST
if opt == "Post":

    with st.form("food_uploader_form"):

        n = st.text_input("Name")
        p = st.number_input("Price", min_value=0.0)
        i = st.text_input("Image URL")

        btn = st.form_submit_button("Upload")

    if btn:

        payload = {
            "name": n,
            "price": p,
            "image_url": i
        }

        res = r.post(
            f"{be_server_url}/upload_food_data",
            json=payload
        )

        st.write(res.status_code)
        st.write(res.json())


# GET
elif opt == "Get":

    if st.button("Get Food Items"):

        res = r.get(
            f"{be_server_url}/get_food_data"
        )

        st.write(res.status_code)

        if res.status_code == 200:

            food_items = res.json()

            for item in food_items:

                st.write(f"ID: {item['id']}")
                st.write(f"Name: {item['name']}")
                st.write(f"Price: ₹{item['price']}")

                if item["image_url"]:
                    st.image(item["image_url"], width=200)

                st.divider()


# UPDATE
elif opt == "Update":

    with st.form("update_food_form"):

        food_id = st.number_input(
            "Food ID",
            min_value=1,
            step=1
        )

        n = st.text_input("Updated Name")
        p = st.number_input(
            "Updated Price",
            min_value=0.0
        )

        i = st.text_input("Updated Image URL")

        btn = st.form_submit_button("Update")

    if btn:

        payload = {
            "name": n,
            "price": p,
            "image_url": i
        }

        res = r.put(
            f"{be_server_url}/update_food_item/{food_id}",
            json=payload
        )

        st.write(res.status_code)
        st.write(res.json())


# DELETE
elif opt == "Delete":

    food_id = st.number_input(
        "Food ID",
        min_value=1,
        step=1
    )

    if st.button("Delete Food Item"):

        res = r.delete(
            f"{be_server_url}/delete_food_item/{food_id}"
        )

        st.write(res.status_code)
        st.write(res.json())