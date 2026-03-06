import streamlit as st
import qrcode
from PIL import Image
import io

st.set_page_config(page_title="QR Code Generator", page_icon="🔳")
st.title("🔳 QR Code Generator")
st.write("Enter text or a URL to generate a QR code.")

data = st.text_input("Enter text or URL:")

col1, col2 = st.columns(2)
with col1:
    box_size = st.slider("Box size (pixels)", 5, 20, 10)
with col2:
    border = st.slider("Border thickness", 1, 10, 4)

if data:
    qr = qrcode.QRCode(version=1, box_size=box_size, border=border)
    qr.add_data(data)
    qr.make(fit=True)
    img = qr.make_image(fill_color="black", back_color="white")

    buf = io.BytesIO()
    img.save(buf, format="PNG")
    byte_im = buf.getvalue()

    st.image(byte_im, caption="Your QR Code", width=300)

    st.download_button(
        label="Download QR Code",
        data=byte_im,
        file_name="qrcode.png",
        mime="image/png"
    )
else:
    st.info("👆 Enter some data to generate a QR code.")

st.markdown("---")
st.markdown("Built with Streamlit and qrcode")