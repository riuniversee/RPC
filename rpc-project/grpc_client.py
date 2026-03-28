import grpc
import service_pb2
import service_pb2_grpc

channel = grpc.insecure_channel('localhost:50051')
stub = service_pb2_grpc.RPCServiceStub(channel)

token = "valid_token"

print("Counter:", stub.Increment(service_pb2.TokenRequest(token=token)).result)

with open("test.jpg", "rb") as f:
    data = f.read()

res = stub.Upload(service_pb2.FileRequest(token=token, file=data))
print("Upload:", res.filename, res.size)