package a3_1_mod3_cs1.mounika.api

import retrofit2.Retrofit
import retrofit2.converter.gson.GsonConverterFactory

object RetrofitClient {
    // Change this to your computer's IP address when running on a real device
    private const val BASE_URL = "http://10.0.2.2:5000/" // For emulator
    // private const val BASE_URL = "http://YOUR_IP_ADDRESS:5000/" // For real device

    val instance: ApiService by lazy {
        Retrofit.Builder()
            .baseUrl(BASE_URL)
            .addConverterFactory(GsonConverterFactory.create())
            .build()
            .create(ApiService::class.java)
    }
}