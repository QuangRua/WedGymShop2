# Sử dụng .NET SDK 8.0 để hỗ trợ biên dịch trực tiếp và Hot Reload (dotnet watch)
FROM mcr.microsoft.com/dotnet/sdk:8.0
WORKDIR /src

# Sao chép mã nguồn vào container
COPY . .

# Cấu hình biến môi trường:
# - DOTNET_USE_POLLING_FILE_WATCHER=1: Giúp Docker trên Windows phát hiện ngay khi bạn lưu file
# - ASPNETCORE_URLS=http://0.0.0.0:8080: Lắng nghe trên mọi interface mạng của container
ENV DOTNET_USE_POLLING_FILE_WATCHER=1
ENV ASPNETCORE_URLS=http://0.0.0.0:8080
EXPOSE 8080

# Chạy với lệnh dotnet watch và --no-launch-profile để lắng nghe đúng cổng 8080 trong Docker
ENTRYPOINT ["dotnet", "watch", "run", "--project", "GYM-MANAGEMENT-SYSTEM/GYM-MANAGEMENT-SYSTEM.csproj", "--non-interactive", "--no-launch-profile"]
