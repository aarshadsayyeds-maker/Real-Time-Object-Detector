import cv2
from google import genai
from google.genai import types
from ultralytics import YOLOE

client = genai.Client()  # reads GEMINI_API_KEY
model = YOLOE("yoloe-26s-seg-pf.pt")
cam = cv2.VideoCapture(0)
answer = "Press a to identify"

while True:
    ok, frame = cam.read()
    if not ok:
        break
    view = model(frame, conf=0.25, verbose=False)[0].plot(masks=False)
    cv2.putText(view, answer[:60], (10, 30),
                cv2.FONT_HERSHEY_SIMPLEX, 0.7, (0, 255, 0), 2)
    cv2.imshow("Detector - a: identify, q: quit", view)
    key = cv2.waitKey(1) & 0xFF

    if key == ord("a"):
        _, jpg = cv2.imencode(".jpg", frame)
        try:
            reply = client.models.generate_content(
                model="gemini-3.1-flash-lite",
                contents=[
                    types.Part.from_bytes(data=jpg.tobytes(), mime_type="image/jpeg"),
                    "Name the main object being shown, in under 8 words.",
                ],
            )
            answer = reply.text.strip()
        except Exception as e:
            answer = "Error - see CMD window"
            print(e)
        print(answer)
    if key == ord("q"):
        break

cam.release()
cv2.destroyAllWindows()