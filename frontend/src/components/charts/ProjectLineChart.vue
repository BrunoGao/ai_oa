<template>
  <BaseChart :option="chartOption" :height="height" />
</template>

<script setup>
import { computed } from 'vue'
import BaseChart from './BaseChart.vue'

const props = defineProps({
  height: {
    type: String,
    default: '320px'
  }
})

const chartOption = computed(() => ({
  tooltip: {
    trigger: 'axis',
    backgroundColor: 'rgba(255, 255, 255, 0.95)',
    borderColor: 'rgba(106, 90, 249, 0.2)',
    borderWidth: 1,
    textStyle: {
      color: '#374151',
      fontSize: 13
    },
    padding: 12,
    borderRadius: 8,
    shadowBlur: 10,
    shadowColor: 'rgba(0, 0, 0, 0.08)'
  },
  legend: {
    top: '2%',
    right: '5%',
    textStyle: {
      color: '#6b7280',
      fontSize: 12,
      fontFamily: 'Inter, sans-serif'
    },
    itemWidth: 16,
    itemHeight: 10,
    borderRadius: 2
  },
  grid: {
    left: '5%',
    right: '5%',
    bottom: '5%',
    top: '15%',
    containLabel: true
  },
  xAxis: {
    type: 'category',
    boundaryGap: false,
    data: ['Jan', 'Feb', 'Mar', 'Apr', 'May', 'Jun', 'Jul', 'Aug', 'Sep'],
    axisLine: {
      lineStyle: {
        color: '#e5e7eb'
      }
    },
    axisTick: {
      show: false
    },
    axisLabel: {
      color: '#6b7280',
      fontSize: 12,
      fontFamily: 'Inter, sans-serif'
    }
  },
  yAxis: {
    type: 'value',
    axisLine: {
      show: false
    },
    axisTick: {
      show: false
    },
    splitLine: {
      lineStyle: {
        color: 'rgba(0, 0, 0, 0.05)',
        type: 'dashed'
      }
    },
    axisLabel: {
      color: '#9ca3af',
      fontSize: 12,
      fontFamily: 'Inter, sans-serif'
    }
  },
  series: [
    {
      name: 'Completed',
      type: 'line',
      smooth: true,
      data: [5, 8, 12, 15, 18, 22, 25, 28, 32],
      lineStyle: {
        color: '#22C55E',
        width: 3,
        shadowBlur: 8,
        shadowColor: 'rgba(34, 197, 94, 0.3)',
        shadowOffsetY: 2
      },
      itemStyle: {
        color: '#22C55E',
        borderWidth: 2,
        borderColor: '#fff'
      },
      symbolSize: 6,
      areaStyle: {
        color: {
          type: 'linear',
          x: 0,
          y: 0,
          x2: 0,
          y2: 1,
          colorStops: [
            {
              offset: 0,
              color: 'rgba(34, 197, 94, 0.25)'
            },
            {
              offset: 1,
              color: 'rgba(34, 197, 94, 0.02)'
            }
          ]
        }
      }
    },
    {
      name: 'In Progress',
      type: 'line',
      smooth: true,
      data: [3, 5, 7, 9, 11, 13, 15, 16, 18],
      lineStyle: {
        color: '#6A5AF9',
        width: 3,
        shadowBlur: 8,
        shadowColor: 'rgba(106, 90, 249, 0.3)',
        shadowOffsetY: 2
      },
      itemStyle: {
        color: '#6A5AF9',
        borderWidth: 2,
        borderColor: '#fff'
      },
      symbolSize: 6,
      areaStyle: {
        color: {
          type: 'linear',
          x: 0,
          y: 0,
          x2: 0,
          y2: 1,
          colorStops: [
            {
              offset: 0,
              color: 'rgba(106, 90, 249, 0.25)'
            },
            {
              offset: 1,
              color: 'rgba(106, 90, 249, 0.02)'
            }
          ]
        }
      }
    },
    {
      name: 'Planned',
      type: 'line',
      smooth: true,
      data: [2, 4, 5, 7, 8, 10, 12, 14, 15],
      lineStyle: {
        color: '#F97316',
        width: 3,
        shadowBlur: 8,
        shadowColor: 'rgba(249, 115, 22, 0.3)',
        shadowOffsetY: 2
      },
      itemStyle: {
        color: '#F97316',
        borderWidth: 2,
        borderColor: '#fff'
      },
      symbolSize: 6,
      areaStyle: {
        color: {
          type: 'linear',
          x: 0,
          y: 0,
          x2: 0,
          y2: 1,
          colorStops: [
            {
              offset: 0,
              color: 'rgba(249, 115, 22, 0.25)'
            },
            {
              offset: 1,
              color: 'rgba(249, 115, 22, 0.02)'
            }
          ]
        }
      }
    }
  ]
}))
</script>
