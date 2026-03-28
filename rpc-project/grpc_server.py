import grpc
from concurrent import futures
import service_pb2
import service_pb2_grpc

counter = 0

class RPCService(service_pb2_grpc.RPCServiceServicer):
    def Increment(self, request, context):
        if request.token != "valid_token":
            context.abort(401, "Invalid Token")

        global counter
        counter += 1
        return service_pb2.CounterResponse(result=counter)

    def Upload(self, request, context):
        if request.token != "valid_token":
            context.abort(401, "Invalid Token")

        with open("grpc.jpg", "wb") as f:
            f.write(request.file)

        return service_pb2.FileResponse(
            filename="grpc.jpg",
            size=len(request.file)
        )

def serve():
    server = grpc.server(futures.ThreadPoolExecutor(max_workers=10))
    service_pb2_grpc.add_RPCServiceServicer_to_server(RPCService(), server)
    server.add_insecure_port('[::]:50051')
    server.start()
    server.wait_for_termination()

serve()